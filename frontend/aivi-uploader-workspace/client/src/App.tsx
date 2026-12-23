import { useEffect, useMemo, useState, type FormEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { SafeAreaTopScrim } from "@hatch/space-sdk/client";
import { actionFields } from "@hatch/space-sdk/fields" with { type: "macro" };
import type { Actions } from "../../server/src/actions";
import { api, type ApiResponse } from "./api";

const FIELDS = actionFields<typeof Actions>();
type Item = ApiResponse<typeof api, "getWorkspace">["items"][number];
type Social = ApiResponse<typeof api, "getWorkspace">["socials"][number];
type Filter = "all" | "ready" | "scheduled" | "done";

const SETUP_STEPS = [
  {
    key: "project",
    title: "Create a Google Cloud project",
    detail:
      "Log in at console.cloud.google.com with the Google account for Aivi Ethical and create a project named AIVI Uploader.",
    link: "https://console.cloud.google.com",
    linkLabel: "Open Google Cloud",
  },
  {
    key: "api",
    title: "Enable the YouTube Data API v3",
    detail: "Left menu → APIs & Services → Library → YouTube Data API v3 → Enable.",
    link: "https://console.cloud.google.com/apis/library",
    linkLabel: "Open the API Library",
  },
  {
    key: "consent",
    title: "OAuth consent screen (External)",
    detail:
      "Set the app name to AIVI Uploader. Under test users, add the same email that owns the Aivi Ethical channel — this is required, otherwise login will not work.",
    link: "https://console.cloud.google.com/apis/credentials/consent",
    linkLabel: "Open the consent screen",
  },
  {
    key: "credentials",
    title: "OAuth client ID — Desktop app — JSON download",
    detail:
      "Credentials → Create Credentials → OAuth client ID → Desktop app → Download JSON. Send the file to Muse; do not put the secret in this workspace.",
    link: "https://console.cloud.google.com/apis/credentials",
    linkLabel: "Open Credentials",
  },
  {
    key: "login",
    title: "One-time login permission (Allow)",
    detail:
      "Muse will run the login; choose the Boss account and click Allow. If 'Google hasn't verified this app' appears, go to Advanced → Go to AIVI Uploader — it is our own app.",
    link: "",
    linkLabel: "",
  },
  {
    key: "test-upload",
    title: "First test upload",
    detail:
      "Done ✓ Private test uploads succeeded on both channels and no private lock was applied.",
    link: "",
    linkLabel: "",
  },
  {
    key: "audit",
    title: "YouTube API audit (if a lock appears)",
    detail:
      "No lock was applied, so no audit was needed. If a lock ever appears later, we will fill in this form.",
    link: "https://support.google.com/youtube/contact/yt_api_form",
    linkLabel: "Open the audit form",
  },
];

const STATUS_LABEL: Record<Item["uploadStatus"], string> = {
  ready: "READY",
  scheduled: "SCHEDULED",
  uploaded: "UPLOADED",
  public: "PUBLIC ✓",
  paused: "PAUSED",
};
const CHECK_LABEL: Record<Item["finalCheck"], string> = {
  approved: "FINAL CHECK ✓ APPROVED",
  pending: "FINAL CHECK PENDING",
  rejected: "FINAL CHECK ✗ REJECTED",
};
const CHANNEL_LABEL: Record<Item["channel"], string> = {
  ethical: "@AIVI-DARKNET-ETHICAL",
  main: "@AIVIDARKNET",
  instagram: "@aivi0aivi",
};
const KIND_LABEL: Record<Item["kind"], string> = {
  short: "SHORT",
  long: "LONG",
  reel: "REEL",
};

// All three board sections — so the Boss sees everything in one list.
const BOARD_SECTIONS: Array<{
  channel: Item["channel"];
  title: string;
  handle: string;
  schedule: string;
  color: string;
  emptyText: string;
}> = [
  {
    channel: "instagram",
    title: "Instagram Reels",
    handle: "@aivi0aivi",
    schedule: "2 REELS DAILY · AFTERNOON ~1:17 + EVENING ~8:00 IST · FINAL CHECK ✓ APPROVED ONLY",
    color: "#ff7aa8",
    emptyText: "There is no reel on the board yet.",
  },
  {
    channel: "ethical",
    title: "YouTube Shorts",
    handle: "@AIVI-DARKNET-ETHICAL",
    schedule: "1 SHORT DAILY · PUBLIC 7:30 PM IST",
    color: "#ff2a3c",
    emptyText: "There is no Short in the queue yet.",
  },
  {
    channel: "main",
    title: "YouTube Long",
    handle: "@AIVIDARKNET",
    schedule: "TUESDAY + FRIDAY · 7:00 PM IST",
    color: "#7db1ff",
    emptyText: "There is no long video on the board yet.",
  },
];

// Inside a section: scheduled first (by time), then ready, then live/public.
function boardOrder(a: Item, b: Item): number {
  const rank = (i: Item) =>
    i.uploadStatus === "scheduled" ? 0 : i.uploadStatus === "ready" ? 1 : i.uploadStatus === "paused" ? 2 : 3;
  const d = rank(a) - rank(b);
  if (d !== 0) return d;
  return (a.scheduledAt ?? "").localeCompare(b.scheduledAt ?? "") || a.sortOrder - b.sortOrder;
}

function fmtIST(iso: string | null): string {
  if (!iso) return "No slot assigned";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return (
    d.toLocaleString("en-IN", {
      timeZone: "Asia/Calcutta",
      weekday: "short",
      day: "numeric",
      month: "short",
      hour: "numeric",
      minute: "2-digit",
      hour12: true,
    }) + " IST"
  );
}

// ISO time in IST for today's/tomorrow's slot (Asia/Calcutta = UTC+5:30, no DST).
function slotISO(daysAhead: number, hour = 19, minute = 30): string {
  const now = new Date();
  const istNow = new Date(now.getTime() + 5.5 * 60 * 60 * 1000);
  const base = new Date(
    Date.UTC(istNow.getUTCFullYear(), istNow.getUTCMonth(), istNow.getUTCDate() + daysAhead),
  );
  const yy = base.getUTCFullYear();
  const mm = String(base.getUTCMonth() + 1).padStart(2, "0");
  const dd = String(base.getUTCDate()).padStart(2, "0");
  const hh = String(hour).padStart(2, "0");
  const min = String(minute).padStart(2, "0");
  return `${yy}-${mm}-${dd}T${hh}:${min}:00+05:30`;
}

// Slot presets for each place: Shorts 7:30, Long 7:00, Instagram afternoon 1:17 / evening 8:00.
function slotPresets(channel: Item["channel"]): Array<{ label: string; iso: string }> {
  if (channel === "instagram") {
    return [
      { label: "Today afternoon ~1:17", iso: slotISO(0, 13, 17) },
      { label: "Today evening ~8:00", iso: slotISO(0, 20, 0) },
      { label: "Tomorrow afternoon ~1:17", iso: slotISO(1, 13, 17) },
      { label: "Tomorrow evening ~8:00", iso: slotISO(1, 20, 0) },
    ];
  }
  if (channel === "main") {
    return [
      { label: "Today 7:00", iso: slotISO(0, 19, 0) },
      { label: "Tomorrow 7:00", iso: slotISO(1, 19, 0) },
      { label: "Day after tomorrow 7:00", iso: slotISO(2, 19, 0) },
    ];
  }
  return [
    { label: "Today 7:30", iso: slotISO(0, 19, 30) },
    { label: "Tomorrow 7:30", iso: slotISO(1, 19, 30) },
    { label: "Day after tomorrow 7:30", iso: slotISO(2, 19, 30) },
  ];
}

function useCountdown(targetIso: string | null) {
  const [now, setNow] = useState(() => Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 30000);
    return () => clearInterval(t);
  }, []);
  if (!targetIso) return "";
  const diff = new Date(targetIso).getTime() - now;
  if (Number.isNaN(diff)) return "";
  if (diff <= 0) return "The time has come — check that it is public";
  const mins = Math.floor(diff / 60000);
  const h = Math.floor(mins / 60);
  const m = mins % 60;
  if (h >= 24) return `${Math.floor(h / 24)} days ${h % 24} hours remaining`;
  if (h > 0) return `${h} hours ${m} minutes remaining`;
  return `${m} minutes remaining`;
}

export function App() {
  const queryClient = useQueryClient();
  const ws = useQuery({ queryKey: ["workspace"], queryFn: () => api.getWorkspace({}) });
  const invalidate = () => queryClient.invalidateQueries({ queryKey: ["workspace"] });
  const [filter, setFilter] = useState<Filter>("all");
  const [openId, setOpenId] = useState<number | null>(null);
  const [copied, setCopied] = useState("");
  const [notice, setNotice] = useState("");

  const update = useMutation({
    mutationFn: (args: Parameters<typeof api.updateItem>[0]) => api.updateItem(args),
    onSuccess: () => { setNotice(""); invalidate(); },
    onError: (e) => setNotice(e instanceof Error ? e.message : "It was not saved; please try again."),
  });
  const setStep = useMutation({
    mutationFn: (args: { stepKey: string; done: boolean }) => api.setSetupStep(args),
    onError: (e) => setNotice(e instanceof Error ? e.message : "The step was not saved."),
    onSettled: invalidate,
  });
  const remove = useMutation({
    mutationFn: (id: number) => api.deleteItem({ id }),
    onError: (e) => setNotice(e instanceof Error ? e.message : "It was not deleted."),
    onSettled: invalidate,
  });

  const items = useMemo(() => ws.data?.items ?? [], [ws.data]);
  const setupDone = useMemo(() => {
    const map = new Map((ws.data?.setup ?? []).map((s) => [s.stepKey, s.done]));
    return SETUP_STEPS.map((s) => ({ ...s, done: map.get(s.key) ?? false }));
  }, [ws.data]);
  const setupCount = setupDone.filter((s) => s.done).length;
  const uploaderReady = setupCount >= 5;

  const nextScheduled = items
    .filter((i) => i.uploadStatus === "scheduled" && i.scheduledAt)
    .sort((a, b) => (a.scheduledAt ?? "").localeCompare(b.scheduledAt ?? ""))[0];
  const hero = nextScheduled ?? items.find((i) => i.uploadStatus === "ready" && i.finalCheck === "approved");
  const countdown = useCountdown(hero?.scheduledAt ?? null);

  const counts = {
    ready: items.filter((i) => i.uploadStatus === "ready" && i.finalCheck === "approved").length,
    scheduled: items.filter((i) => i.uploadStatus === "scheduled").length,
    done: items.filter((i) => i.uploadStatus === "uploaded" || i.uploadStatus === "public").length,
    pending: items.filter((i) => i.finalCheck !== "approved").length,
  };

  const visible = items.filter((i) => {
    if (filter === "ready") return i.uploadStatus === "ready";
    if (filter === "scheduled") return i.uploadStatus === "scheduled";
    if (filter === "done") return i.uploadStatus === "uploaded" || i.uploadStatus === "public";
    return true;
  });

  async function copyText(label: string, text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(label);
      setTimeout(() => setCopied(""), 2000);
    } catch {
      setNotice("Copy failed — select the text and copy it manually.");
    }
  }

  return (
    <div className="min-h-screen">
      <SafeAreaTopScrim backgroundColor="var(--bg)" />
      <main className="mx-auto w-full max-w-3xl px-4 pb-16">
        {/* Status strip */}
        <section aria-label="Uploader status" className="pt-5">
          <p className="font-term text-xs tracking-widest text-[var(--dim)]">
            AIVI DARKNET <span className="text-[var(--accent)]">●</span> OUR OWN UPLOADER · OFFICIAL YOUTUBE API · NO THIRD PARTY
          </p>
          <div className="mt-3 flex flex-wrap items-center gap-2">
            <span
              className="font-term rounded-full border px-3 py-1 text-xs font-bold"
              style={{
                borderColor: uploaderReady ? "var(--green)" : "var(--yellow)",
                color: uploaderReady ? "var(--green)" : "var(--yellow)",
              }}
            >
              {uploaderReady ? "UPLOADER READY ✓" : `SETUP PENDING · ${setupCount}/${SETUP_STEPS.length} STEP`}
            </span>
            <span className="font-term rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--dim)]">
              YOUTUBE SHORTS · DAILY 7:30 PM IST
            </span>
            <span className="font-term rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--dim)]">
              YOUTUBE LONG · TUESDAY + FRIDAY 7:00 PM IST
            </span>
            <span
              className="font-term rounded-full border px-3 py-1 text-xs font-bold"
              style={{ borderColor: "#e1306c", color: "#ff7aa8" }}
            >
              INSTAGRAM @aivi0aivi · CONNECTED ✓ · 2 REELS DAILY ~1:17 / ~8:00 IST
            </span>
          </div>
          <div className="mt-4 grid grid-cols-4 gap-2 text-center">
            {[
              { n: counts.ready, label: "READY" },
              { n: counts.scheduled, label: "SCHEDULED" },
              { n: counts.done, label: "UPLOADED" },
              { n: counts.pending, label: "CHECK PENDING" },
            ].map((c) => (
              <div key={c.label} className="neon-card px-1 py-3">
                <div className="font-display text-2xl font-black">{c.n}</div>
                <div className="font-term mt-0.5 text-[10px] tracking-wider text-[var(--dim)]">{c.label}</div>
              </div>
            ))}
          </div>
        </section>

        {notice && (
          <p role="alert" className="mt-4 rounded-xl border border-[var(--accent)] bg-[rgba(255,42,60,0.1)] px-4 py-3 text-sm">
            {notice}
          </p>
        )}
        {ws.isPending && <p className="py-16 text-center text-[var(--dim)]">Loading the queue…</p>}
        {ws.error && (
          <div className="py-16 text-center">
            <p className="text-[var(--dim)]">The workspace did not load.</p>
            <button type="button" onClick={() => ws.refetch()} className="mt-3 rounded-full bg-[var(--accent)] px-5 py-2 font-bold text-white">
              Try again
            </button>
          </div>
        )}

        {ws.data && hero && (
          <section aria-label="Next upload" className="neon-hero mt-5 p-5">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-term rounded bg-[var(--accent)] px-2 py-0.5 text-[11px] font-bold tracking-wider text-white">
                {hero.uploadStatus === "scheduled" ? "NEXT UPLOAD" : "NEXT READY"}
              </span>
              <span className="font-term text-xs font-bold text-[var(--dim)]">
                {KIND_LABEL[hero.kind]} · {CHANNEL_LABEL[hero.channel]}
              </span>
              <span className="font-term text-xs font-bold" style={{ color: "var(--green)" }}>
                {CHECK_LABEL[hero.finalCheck]}
              </span>
              {hero.durationText && <span className="font-term text-xs text-[var(--dim)]">{hero.durationText}</span>}
              {hero.coverText && (
                <span className="font-term rounded border border-[var(--yellow)] px-2 py-0.5 text-[11px] font-bold text-[var(--yellow)]">
                  {hero.coverText}
                </span>
              )}
            </div>
            <h1 className="font-display mt-3 text-[28px] font-black leading-tight">{hero.title}</h1>
            <p className="font-term mt-2 text-sm text-[var(--blue)]" style={{ color: "#7db1ff" }}>
              {hero.scheduledAt ? fmtIST(hero.scheduledAt) : "No slot assigned yet — assign one below"}
              {countdown ? <span className="text-[var(--yellow)]"> · {countdown}</span> : null}
            </p>
            {hero.note && <p className="mt-2 text-sm text-[var(--dim)]">{hero.note}</p>}

            <div className="mt-4 flex flex-wrap gap-2">
              <CopyBtn label="Title copy" copied={copied === `hero-title`} onClick={() => copyText("hero-title", hero.title)} />
              {hero.description && (
                <CopyBtn label="Description copy" copied={copied === "hero-desc"} onClick={() => copyText("hero-desc", hero.description)} />
              )}
              {hero.pinnedComment && (
                <CopyBtn label="Pinned comment copy" copied={copied === "hero-pin"} onClick={() => copyText("hero-pin", hero.pinnedComment)} />
              )}
              {hero.driveUrl && (
                <a
                  href={hero.driveUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex min-h-9 items-center rounded-full bg-[var(--blue)] px-4 py-2 text-sm font-bold text-white"
                >
                  Drive pack open ↗
                </a>
              )}
            </div>
            <p className="font-term mt-4 text-[11px] leading-relaxed text-[var(--dim)]">
              {hero.channel === "instagram"
                ? "INSTAGRAM: ONLY FINAL CHECK ✓ APPROVED REELS GO OUT · CAPTION + HASHTAGS READY"
                : "SETTINGS: MADE FOR KIDS = NO · AI DISCLOSURE = YES · HINDI · EDUCATION · COMMENTS ON"}
            </p>
          </section>
        )}

        {ws.data && !hero && (
          <section className="neon-hero mt-5 p-5">
            <h1 className="font-display text-2xl font-black">The queue is empty</h1>
            <p className="mt-2 text-sm text-[var(--dim)]">
              As soon as a Final Check APPROVED video or reel arrives, add the pack below — anything without APPROVED will not move ahead to upload, Boss.
            </p>
          </section>
        )}

        {/* Queue */}
        <section aria-label="Upload board all three place" className="mt-8">
          <h2 className="font-display text-xl font-black">Upload board — all three place</h2>
          <p className="mt-1 text-sm text-[var(--dim)]">YouTube Shorts, YouTube Long and Instagram reels — all in one list, Boss. Only Final Check ✓ APPROVED items move ahead.</p>
          <div className="mt-3 flex flex-wrap gap-2" role="tablist" aria-label="Queue filter">
            {(
              [
                ["all", "All"],
                ["ready", "Ready"],
                ["scheduled", "Scheduled"],
                ["done", "UPLOADED"],
              ] as Array<[Filter, string]>
            ).map(([key, label]) => (
              <button
                key={key}
                type="button"
                role="then"
                aria-selected={filter === key}
                onClick={() => setFilter(key)}
                className="rounded-full border px-4 py-1.5 text-sm font-bold"
                style={
                  filter === key
                    ? { background: "var(--accent)", borderColor: "var(--accent)", color: "#fff" }
                    : { borderColor: "var(--border)", color: "var(--dim)" }
                }
              >
                {label}
              </button>
            ))}
          </div>

          {BOARD_SECTIONS.map((section) => {
            const sectionItems = visible
              .filter((i) => i.channel === section.channel)
              .sort(boardOrder);
            if (filter !== "all" && sectionItems.length === 0) return null;
            return (
              <div key={section.channel} className="mt-6 first:mt-4">
                <div
                  className="flex flex-wrap items-center gap-2 border-b pb-2"
                  style={{ borderColor: section.color }}
                >
                  <h3 className="font-display text-lg font-black" style={{ color: section.color }}>
                    {section.title}
                  </h3>
                  <span className="font-term text-xs font-bold text-[var(--dim)]">{section.handle}</span>
                  <span
                    className="font-term rounded px-2 py-0.5 text-[11px] font-bold"
                    style={{ color: "var(--green)", border: "1px solid var(--green)" }}
                  >
                    CONNECTED ✓
                  </span>
                  <span className="font-term text-xs text-[#7db1ff]">{section.schedule}</span>
                </div>
                <div className="mt-3 space-y-2">
                  {sectionItems.map((item) => (
                    <QueueCard
                      key={item.id}
                      item={item}
                      open={openId === item.id}
                      onToggle={() => setOpenId(openId === item.id ? null : item.id)}
                      copied={copied}
                      onCopy={copyText}
                      onUpdate={(args) => update.mutate({ id: item.id, ...args })}
                      onDelete={() => remove.mutate(item.id)}
                      busy={update.isPending}
                    />
                  ))}
                  {sectionItems.length === 0 && (
                    <p className="neon-card p-5 text-center text-sm text-[var(--dim)]">
                      {section.emptyText}
                    </p>
                  )}
                </div>
              </div>
            );
          })}
          {ws.data && visible.length === 0 && (
            <p className="neon-card mt-4 p-5 text-center text-sm text-[var(--dim)]">
              There is nothing in this filter.
            </p>
          )}
        </section>


        {ws.data && (
          <SocialSection socials={ws.data.socials} onDone={invalidate} onError={setNotice} />
        )}

        {/* Setup */}
        <section aria-label="Uploader setup" className="mt-8">
          <div className="flex items-end justify-between gap-3">
            <h2 className="font-display text-xl font-black">Setup — step by step</h2>
            <span className="font-term text-xs text-[var(--dim)]">{setupCount}/{SETUP_STEPS.length} HO GAYE</span>
          </div>
          <div className="mt-2 h-2 overflow-hidden rounded-full bg-[var(--surface2)]" role="progressbar" aria-valuenow={setupCount} aria-valuemin={0} aria-valuemax={SETUP_STEPS.length} aria-label="Setup progress">
            <div
              className="h-full rounded-full transition-all"
              style={{ width: `${(setupCount / SETUP_STEPS.length) * 100}%`, background: "linear-gradient(90deg, var(--accent), var(--blue))" }}
            />
          </div>
          <ol className="mt-3 space-y-2">
            {setupDone.map((step, idx) => (
              <li key={step.key} className="neon-card p-4" style={step.done ? { opacity: 0.72 } : undefined}>
                <label className="flex cursor-pointer items-start gap-3">
                  <input
                    type="checkbox"
                    checked={step.done}
                    aria-label={`Step ${idx + 1}: ${step.title} is done`}
                    onChange={(e) => setStep.mutate({ stepKey: step.key, done: e.target.checked })}
                    className="mt-1 h-5 w-5 shrink-0 accent-[#2ee06f]"
                  />
                  <span>
                    <span className="font-term text-[11px] tracking-widest text-[var(--dim)]">STEP {idx + 1}</span>
                    <span className={`font-display block text-base font-bold ${step.done ? "line-through" : ""}`}>
                      {step.title} {step.done && <span style={{ color: "var(--green)" }}>✓</span>}
                    </span>
                    <span className="mt-1 block text-sm leading-relaxed text-[var(--dim)]">{step.detail}</span>
                  </span>
                </label>
                {step.link && (
                  <a href={step.link} target="_blank" rel="noreferrer" className="font-term ml-8 mt-2 inline-block py-1 text-xs font-bold text-[#7db1ff] underline underline-offset-4">
                    {step.linkLabel} ↗
                  </a>
                )}
              </li>
            ))}
          </ol>
          <p className="mt-3 rounded-xl border border-[rgba(46,224,111,0.45)] bg-[rgba(46,224,111,0.07)] px-4 py-3 text-sm leading-relaxed">
            <strong style={{ color: "var(--green)" }}>Everything is connected ✓</strong> Both YouTube channels are connected through our own uploader, the test uploads passed and <strong>no private lock was applied</strong> — now the agent will schedule-upload itself; no manual work is needed. Never put a secret file here.
          </p>
        </section>

        <AddPackForm onDone={invalidate} onError={setNotice} />

        <section aria-label="Upload's niyam" className="neon-card mt-10 p-5">
          <h2 className="font-display text-base font-black">Upload's niyam</h2>
          <ul className="mt-2 list-disc space-y-1.5 pl-5 text-sm leading-relaxed text-[var(--dim)]">
            <li>Only <strong className="text-[var(--text)]">Final Check ✓ APPROVED</strong> videos will be scheduled/uploaded — anything without APPROVED stops here.</li>
            <li>Shorts only on <strong className="text-[var(--text)]">@AIVI-DARKNET-ETHICAL</strong>, long only on <strong className="text-[var(--text)]">@AIVIDARKNET</strong>, reels only on <strong className="text-[var(--text)]">Instagram @aivi0aivi</strong>.</li>
            <li>Short daily in the evening at <strong className="text-[var(--text)]">7:30 IST</strong>, long <strong className="text-[var(--text)]">Tuesday + Friday 7:00 IST</strong>, Instagram 2 reels daily <strong className="text-[var(--text)]">afternoon ~1:17 and evening ~8:00 IST</strong>.</li>
            <li>Always reply to comments in the first hour after it goes public.</li>
            <li>No third party — channel access stays only with the Boss's Google account.</li>
          </ul>
        </section>
      </main>
    </div>
  );
}

function CopyBtn({ label, copied, onClick }: { label: string; copied: boolean; onClick: () => void }) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-label={label}
      className="rounded-full border border-[var(--border)] bg-[rgba(255,255,255,0.04)] px-4 py-2 text-sm font-bold"
      style={copied ? { borderColor: "var(--green)", color: "var(--green)" } : undefined}
    >
      {copied ? "Copied ✓" : label}
    </button>
  );
}

function QueueCard({
  item,
  open,
  onToggle,
  copied,
  onCopy,
  onUpdate,
  onDelete,
  busy,
}: {
  item: Item;
  open: boolean;
  onToggle: () => void;
  copied: string;
  onCopy: (label: string, text: string) => void;
  onUpdate: (args: {
    finalCheck?: Item["finalCheck"];
    uploadStatus?: Item["uploadStatus"];
    scheduledAt?: string | null;
    youtubeUrl?: string;
  }) => void;
  onDelete: () => void;
  busy: boolean;
}) {
  const [ytUrl, setYtUrl] = useState(item.youtubeUrl);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const approved = item.finalCheck === "approved";
  const statusColor =
    item.uploadStatus === "public"
      ? "var(--green)"
      : item.uploadStatus === "scheduled"
        ? "#7db1ff"
        : item.uploadStatus === "paused" || item.finalCheck === "rejected"
          ? "var(--accent)"
          : "var(--yellow)";

  return (
    <article className="neon-card p-4">
      <button type="button" onClick={onToggle} aria-expanded={open} aria-label={`${item.title}'s detail ${open ? "close" : "open"}`} className="block w-full text-left">
        <div className="flex flex-wrap items-center gap-2">
          <span className="font-term rounded px-2 py-0.5 text-[11px] font-bold" style={{ color: statusColor, border: `1px solid ${statusColor}` }}>
            {STATUS_LABEL[item.uploadStatus]}
          </span>
          <span className="font-term text-[11px] font-bold" style={{ color: approved ? "var(--green)" : "var(--dim)" }}>
            {CHECK_LABEL[item.finalCheck]}
          </span>
          <span className="font-term text-[11px] text-[var(--dim)]">
            {KIND_LABEL[item.kind]} · {CHANNEL_LABEL[item.channel]}
            {item.durationText ? ` · ${item.durationText}` : ""}
          </span>
        </div>
        <h3 className="font-display mt-2 text-[17px] font-bold leading-snug">{item.title}</h3>
        <p className="font-term mt-1 text-xs text-[var(--dim)]">
          {item.scheduledAt
            ? fmtIST(item.scheduledAt)
            : item.uploadStatus === "public"
              ? "LIVE ✓"
              : "No slot assigned"}
          {item.coverText ? ` · Cover: ${item.coverText}` : ""}
        </p>
        {item.note && (item.uploadStatus === "public" || item.uploadStatus === "scheduled") && (
          <p
            className="mt-1 text-sm leading-relaxed"
            style={{ color: item.uploadStatus === "public" ? "var(--green)" : "var(--dim)" }}
          >
            {item.note}
          </p>
        )}
      </button>

      {open && (
        <div className="mt-4 border-t border-[var(--border)] pt-4">
          {item.note && <p className="text-sm text-[var(--dim)]">{item.note}</p>}
          {item.videoFile && <p className="font-term mt-1 break-all text-xs text-[var(--dim)]">{item.videoFile}</p>}

          <div className="mt-3 flex flex-wrap gap-2">
            <CopyBtn label="Title copy" copied={copied === `${item.id}-title`} onClick={() => onCopy(`${item.id}-title`, item.title)} />
            {item.description && (
              <CopyBtn label="Description copy" copied={copied === `${item.id}-desc`} onClick={() => onCopy(`${item.id}-desc`, item.description)} />
            )}
            {item.pinnedComment && (
              <CopyBtn label="Pinned copy" copied={copied === `${item.id}-pin`} onClick={() => onCopy(`${item.id}-pin`, item.pinnedComment)} />
            )}
            {item.tags && (
              <CopyBtn label="Tags copy" copied={copied === `${item.id}-tags`} onClick={() => onCopy(`${item.id}-tags`, item.tags)} />
            )}
            {item.driveUrl && (
              <a href={item.driveUrl} target="_blank" rel="noreferrer" className="inline-flex min-h-9 items-center rounded-full bg-[var(--blue)] px-4 py-2 text-sm font-bold text-white">
                Drive pack ↗
              </a>
            )}
            {item.youtubeUrl && (
              <a href={item.youtubeUrl} target="_blank" rel="noreferrer" className="inline-flex min-h-9 items-center rounded-full px-4 py-2 text-sm font-bold text-black" style={{ background: "var(--green)" }}>
                {item.channel === "instagram" ? "View on Instagram ↗" : "View on YouTube ↗"}
              </a>
            )}
          </div>

          {item.description && (
            <details className="mt-3">
              <summary className="cursor-pointer py-1 text-sm font-bold text-[#7db1ff]">Description read</summary>
              <p className="mt-2 whitespace-pre-wrap rounded-xl bg-[rgba(255,255,255,0.03)] p-3 text-sm leading-relaxed text-[var(--dim)]">
                {item.description}
              </p>
            </details>
          )}

          <div className="mt-4">
            <p className="font-term text-[11px] tracking-widest text-[var(--dim)]">FINAL CHECK</p>
            <div className="mt-1.5 flex flex-wrap gap-2">
              {(
                [
                  ["approved", "✓ APPROVED"],
                  ["pending", "Pending"],
                  ["rejected", "✗ REJECTED"],
                ] as Array<[Item["finalCheck"], string]>
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  disabled={busy}
                  aria-pressed={item.finalCheck === key}
                  aria-label={`${item.title} Final Check ${label}`}
                  onClick={() => onUpdate({ finalCheck: key })}
                  className="rounded-full border px-3 py-1.5 text-sm font-bold disabled:opacity-50"
                  style={
                    item.finalCheck === key
                      ? { borderColor: key === "approved" ? "var(--green)" : key === "rejected" ? "var(--accent)" : "var(--yellow)", color: key === "approved" ? "var(--green)" : key === "rejected" ? "var(--accent)" : "var(--yellow)" }
                      : { borderColor: "var(--border)", color: "var(--dim)" }
                  }
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          <div className="mt-4">
            <p className="font-term text-[11px] tracking-widest text-[var(--dim)]">
              SLOT DO ({item.channel === "instagram" ? "AFTERNOON ~1:17 / EVENING ~8:00 IST" : item.channel === "main" ? "7:00 PM IST" : "7:30 PM IST"})
            </p>
            <div className="mt-1.5 flex flex-wrap gap-2">
              {slotPresets(item.channel).map((preset, idx) => (
                <button
                  key={preset.label}
                  type="button"
                  disabled={busy || !approved}
                  aria-label={`${item.title}  ASSIGN A SLOT: ${preset.label}`}
                  onClick={() => onUpdate({ uploadStatus: "scheduled", scheduledAt: preset.iso })}
                  className={
                    idx === 0
                      ? "rounded-full bg-[var(--accent)] px-4 py-2 text-sm font-bold text-white disabled:opacity-40"
                      : "rounded-full border border-[var(--border)] px-4 py-2 text-sm font-bold disabled:opacity-40"
                  }
                >
                  {preset.label}
                </button>
              ))}
              {item.scheduledAt && (
                <button type="button" disabled={busy} onClick={() => onUpdate({ uploadStatus: "ready", scheduledAt: null })} className="rounded-full border border-[var(--border)] px-4 py-2 text-sm font-bold text-[var(--dim)] disabled:opacity-40">
                  Slot remove
                </button>
              )}
            </div>
            {!approved && <p className="mt-1.5 text-xs text-[var(--yellow)]">Get Final Check APPROVED first, then it will get a slot.</p>}
          </div>

          <div className="mt-4">
            <p className="font-term text-[11px] tracking-widest text-[var(--dim)]">UPLOAD STATUS</p>
            <div className="mt-1.5 flex flex-wrap gap-2">
              {(
                [
                  ["ready", "Ready"],
                  ["uploaded", "Uploaded"],
                  ["public", "Public ✓"],
                  ["paused", "Paused"],
                ] as Array<[Item["uploadStatus"], string]>
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  disabled={busy || (!approved && (key === "uploaded" || key === "public"))}
                  aria-pressed={item.uploadStatus === key}
                  aria-label={`${item.title} STATUS ${label}`}
                  onClick={() => onUpdate({ uploadStatus: key })}
                  className="rounded-full border px-3 py-1.5 text-sm font-bold disabled:opacity-40"
                  style={
                    item.uploadStatus === key
                      ? { borderColor: "var(--blue)", color: "#7db1ff" }
                      : { borderColor: "var(--border)", color: "var(--dim)" }
                  }
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          <form
            className="mt-4 flex gap-2"
            onSubmit={(e: FormEvent) => {
              e.preventDefault();
              onUpdate({ youtubeUrl: ytUrl.trim() });
            }}
          >
            <input
              {...FIELDS.updateItem.youtubeUrl}
              aria-label={`${item.title}'s ${item.channel === "instagram" ? "Instagram" : "YouTube"} link`}
              placeholder={item.channel === "instagram" ? "Instagram reel link (after upload)" : "YouTube link (after upload)"}
              value={ytUrl}
              onChange={(e) => setYtUrl(e.target.value)}
              className="min-w-0 flex-1 rounded-xl border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2 text-sm"
            />
            <button type="submit" disabled={busy} className="shrink-0 rounded-xl border border-[var(--border)] px-4 py-2 text-sm font-bold disabled:opacity-40">
              Link save
            </button>
          </form>

          <div className="mt-4">
            {confirmDelete ? (
              <div className="flex flex-wrap items-center gap-2">
                <span className="text-sm">Remove from the queue for sure?</span>
                <button type="button" onClick={onDelete} className="rounded-full bg-[var(--accent)] px-4 py-1.5 text-sm font-bold text-white">
                  Yes, remove
                </button>
                <button type="button" onClick={() => setConfirmDelete(false)} className="rounded-full border border-[var(--border)] px-4 py-1.5 text-sm font-bold">
                  No
                </button>
              </div>
            ) : (
              <button type="button" onClick={() => setConfirmDelete(true)} aria-label={`${item.title} remove from the queue`} className="py-1 text-sm font-bold text-[var(--dim)] underline underline-offset-4">
                Remove from the queue
              </button>
            )}
          </div>
        </div>
      )}
    </article>
  );
}

function AddPackForm({ onDone, onError }: { onDone: () => void; onError: (msg: string) => void }) {
  const [open, setOpen] = useState(false);
  const [title, setTitle] = useState("");
  const [titleError, setTitleError] = useState("");
  const [channel, setChannel] = useState<"ethical" | "main" | "instagram">("ethical");
  const [kind, setKind] = useState<"short" | "long" | "reel">("short");
  const [finalCheck, setFinalCheck] = useState<"approved" | "pending" | "rejected">("pending");
  const [durationText, setDurationText] = useState("");
  const [driveUrl, setDriveUrl] = useState("");
  const [description, setDescription] = useState("");
  const [pinnedComment, setPinnedComment] = useState("");
  const [tags, setTags] = useState("");

  const add = useMutation({
    mutationFn: () =>
      api.addItem({
        title: title.trim(),
        channel,
        kind,
        finalCheck,
        durationText: durationText.trim(),
        driveUrl: driveUrl.trim(),
        description: description.trim(),
        pinnedComment: pinnedComment.trim(),
        tags: tags.trim(),
        coverText: "",
        videoFile: "",
        note: "",
      }),
    onSuccess: () => {
      setTitle(""); setDurationText(""); setDriveUrl(""); setDescription("");
      setPinnedComment(""); setTags(""); setFinalCheck("pending"); setOpen(false);
      onDone();
    },
    onError: (e) => onError(e instanceof Error ? e.message : "The pack was not added; please try again."),
  });

  const inputCls =
    "w-full rounded-xl border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2.5 text-sm";

  return (
    <section aria-label="Add a new pack" className="mt-10">
      <button
        type="button"
        aria-expanded={open}
        onClick={() => setOpen(!open)}
        className="font-display w-full rounded-2xl border border-dashed border-[#2a3a6e] py-4 text-base font-black"
      >
        {open ? "Close the form" : "+ Add a new video pack to the queue"}
      </button>
      {open && (
        <form
          className="neon-card mt-3 space-y-3 p-5"
          onSubmit={(e: FormEvent) => {
            e.preventDefault();
            if (!title.trim()) {
              setTitleError("A title is required — enter the video title.");
              return;
            }
            setTitleError("");
            add.mutate();
          }}
        >
          <div>
            <label htmlFor="pack-title" className="font-term text-[11px] tracking-widest text-[var(--dim)]">TITLE *</label>
            <input id="pack-title" {...FIELDS.addItem.title} value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Indian Hinglish title" className={inputCls} />
            {titleError && <p role="alert" className="mt-1 text-sm text-[var(--accent)]">{titleError}</p>}
          </div>
          <div className="grid grid-cols-3 gap-2">
            <div>
              <label htmlFor="pack-channel" className="font-term text-[11px] tracking-widest text-[var(--dim)]">CHANNEL</label>
              <select id="pack-channel" value={channel} onChange={(e) => setChannel(e.target.value as "ethical" | "main" | "instagram")} className={inputCls}>
                <option value="ethical">Aivi Ethical (Shorts)</option>
                <option value="main">AIVI DARKNET (Long)</option>
                <option value="instagram">Instagram @aivi0aivi</option>
              </select>
            </div>
            <div>
              <label htmlFor="pack-kind" className="font-term text-[11px] tracking-widest text-[var(--dim)]">TYPE</label>
              <select id="pack-kind" value={kind} onChange={(e) => setKind(e.target.value as "short" | "long" | "reel")} className={inputCls}>
                <option value="short">Short</option>
                <option value="long">Long</option>
                <option value="reel">Reel</option>
              </select>
            </div>
            <div>
              <label htmlFor="pack-check" className="font-term text-[11px] tracking-widest text-[var(--dim)]">FINAL CHECK</label>
              <select id="pack-check" value={finalCheck} onChange={(e) => setFinalCheck(e.target.value as "approved" | "pending" | "rejected")} className={inputCls}>
                <option value="pending">Is pending</option>
                <option value="approved">✓ APPROVED</option>
                <option value="rejected">✗ REJECTED</option>
              </select>
            </div>
          </div>
          <div className="grid grid-cols-2 gap-2">
            <div>
              <label htmlFor="pack-duration" className="font-term text-[11px] tracking-widest text-[var(--dim)]">DURATION</label>
              <input id="pack-duration" {...FIELDS.addItem.durationText} value={durationText} onChange={(e) => setDurationText(e.target.value)} placeholder="1:42" className={inputCls} />
            </div>
            <div>
              <label htmlFor="pack-drive" className="font-term text-[11px] tracking-widest text-[var(--dim)]">DRIVE PACK LINK</label>
              <input id="pack-drive" {...FIELDS.addItem.driveUrl} value={driveUrl} onChange={(e) => setDriveUrl(e.target.value)} placeholder="https://drive.google.com/…" className={inputCls} />
            </div>
          </div>
          <div>
            <label htmlFor="pack-desc" className="font-term text-[11px] tracking-widest text-[var(--dim)]">DESCRIPTION</label>
            <textarea id="pack-desc" {...FIELDS.addItem.description} value={description} onChange={(e) => setDescription(e.target.value)} rows={4} className={inputCls} />
          </div>
          <div>
            <label htmlFor="pack-pin" className="font-term text-[11px] tracking-widest text-[var(--dim)]">PINNED COMMENT</label>
            <input id="pack-pin" {...FIELDS.addItem.pinnedComment} value={pinnedComment} onChange={(e) => setPinnedComment(e.target.value)} className={inputCls} />
          </div>
          <div>
            <label htmlFor="pack-tags" className="font-term text-[11px] tracking-widest text-[var(--dim)]">TAGS</label>
            <input id="pack-tags" {...FIELDS.addItem.tags} value={tags} onChange={(e) => setTags(e.target.value)} placeholder="cyber security hindi, aivi darknet" className={inputCls} />
          </div>
          <button type="submit" disabled={add.isPending} className="w-full rounded-xl bg-[var(--accent)] py-3 font-black text-white disabled:opacity-50">
            {add.isPending ? "Adding…" : "Add to the queue"}
          </button>
        </form>
      )}
    </section>
  );
}

const SOCIAL_STATUS: Record<Social["status"], { label: string; color: string }> = {
  connected: { label: "CONNECTED ✓", color: "var(--green)" },
  live: { label: "LIVE ✓", color: "var(--green)" },
  setup: { label: "SETUP PENDING", color: "var(--yellow)" },
  manual: { label: "MANUAL UPLOAD", color: "#7db1ff" },
  paused: { label: "PAUSED", color: "var(--accent)" },
};

const PLATFORM_COLORS: Array<[RegExp, string]> = [
  [/youtube/i, "#ff2a3c"],
  [/instagram/i, "#e1306c"],
  [/facebook/i, "#2e7bff"],
  [/telegram/i, "#29b6f6"],
  [/whatsapp/i, "#2ee06f"],
  [/linkedin/i, "#4da3ff"],
  [/(^|\s)x(\s|$)|twitter/i, "#eef2ff"],
  [/threads/i, "#c9d4f2"],
];

function platformColor(platform: string): string {
  for (const [re, color] of PLATFORM_COLORS) if (re.test(platform)) return color;
  return "var(--yellow)";
}

function SocialSection({
  socials,
  onDone,
  onError,
}: {
  socials: Social[];
  onDone: () => void;
  onError: (msg: string) => void;
}) {
  const [formOpen, setFormOpen] = useState(false);
  const [platform, setPlatform] = useState("");
  const [platformError, setPlatformError] = useState("");
  const [handle, setHandle] = useState("");
  const [url, setUrl] = useState("");
  const [purpose, setPurpose] = useState("");
  const [scheduleText, setScheduleText] = useState("");
  const [status, setStatus] = useState<Social["status"]>("manual");

  const update = useMutation({
    mutationFn: (args: Parameters<typeof api.updateSocial>[0]) => api.updateSocial(args),
    onSuccess: onDone,
    onError: (e) => onError(e instanceof Error ? e.message : "It was not saved."),
  });
  const remove = useMutation({
    mutationFn: (id: number) => api.deleteSocial({ id }),
    onSuccess: onDone,
    onError: (e) => onError(e instanceof Error ? e.message : "It was not deleted."),
  });
  const add = useMutation({
    mutationFn: () =>
      api.addSocial({
        platform: platform.trim(),
        handle: handle.trim(),
        url: url.trim(),
        purpose: purpose.trim(),
        scheduleText: scheduleText.trim(),
        status,
        note: "",
      }),
    onSuccess: () => {
      setPlatform(""); setHandle(""); setUrl(""); setPurpose("");
      setScheduleText(""); setStatus("manual"); setFormOpen(false);
      onDone();
    },
    onError: (e) => onError(e instanceof Error ? e.message : "The account was not added."),
  });

  const inputCls =
    "w-full rounded-xl border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2.5 text-sm";

  return (
    <section aria-label="All social media" className="mt-8">
      <div className="flex items-end justify-between gap-3">
        <h2 className="font-display text-xl font-black">All social media</h2>
        <span className="font-term text-xs text-[var(--dim)]">{socials.length} ACCOUNT</span>
      </div>

      <div className="mt-3 grid gap-2 sm:grid-cols-2">
        {socials.map((s) => (
          <SocialCard
            key={s.id}
            social={s}
            busy={update.isPending || remove.isPending}
            onStatus={(st) => update.mutate({ id: s.id, status: st })}
            onDelete={() => remove.mutate(s.id)}
          />
        ))}
        {socials.length === 0 && (
          <p className="neon-card p-5 text-sm text-[var(--dim)] sm:col-span-2">
            No social media account has been added yet. Add the first account below.
          </p>
        )}
      </div>

      <button
        type="button"
        aria-expanded={formOpen}
        onClick={() => setFormOpen(!formOpen)}
        className="font-display mt-3 w-full rounded-2xl border border-dashed border-[#2a3a6e] py-3.5 text-base font-black"
      >
        {formOpen ? "Close the form" : "+ Add new social media"}
      </button>
      {formOpen && (
        <form
          className="neon-card mt-3 space-y-3 p-5"
          onSubmit={(e: FormEvent) => {
            e.preventDefault();
            if (!platform.trim()) {
              setPlatformError("A platform name is required — for example Facebook, Telegram, X.");
              return;
            }
            setPlatformError("");
            add.mutate();
          }}
        >
          <div className="grid grid-cols-2 gap-2">
            <div>
              <label htmlFor="social-platform" className="font-term text-[11px] tracking-widest text-[var(--dim)]">PLATFORM *</label>
              <input id="social-platform" {...FIELDS.addSocial.platform} value={platform} onChange={(e) => setPlatform(e.target.value)} placeholder="Facebook / Telegram / X" className={inputCls} />
            </div>
            <div>
              <label htmlFor="social-handle" className="font-term text-[11px] tracking-widest text-[var(--dim)]">HANDLE / NAME</label>
              <input id="social-handle" {...FIELDS.addSocial.handle} value={handle} onChange={(e) => setHandle(e.target.value)} placeholder="@aividarknet" className={inputCls} />
            </div>
          </div>
          {platformError && <p role="alert" className="text-sm text-[var(--accent)]">{platformError}</p>}
          <div>
            <label htmlFor="social-url" className="font-term text-[11px] tracking-widest text-[var(--dim)]">PROFILE LINK</label>
            <input id="social-url" {...FIELDS.addSocial.url} value={url} onChange={(e) => setUrl(e.target.value)} placeholder="https://…" className={inputCls} />
          </div>
          <div className="grid grid-cols-2 gap-2">
            <div>
              <label htmlFor="social-purpose" className="font-term text-[11px] tracking-widest text-[var(--dim)]">WHAT GOES HERE</label>
              <input id="social-purpose" {...FIELDS.addSocial.purpose} value={purpose} onChange={(e) => setPurpose(e.target.value)} placeholder="1 post / reel daily" className={inputCls} />
            </div>
            <div>
              <label htmlFor="social-schedule" className="font-term text-[11px] tracking-widest text-[var(--dim)]">SCHEDULE</label>
              <input id="social-schedule" {...FIELDS.addSocial.scheduleText} value={scheduleText} onChange={(e) => setScheduleText(e.target.value)} placeholder="Daily 8:00 PM IST" className={inputCls} />
            </div>
          </div>
          <div>
            <label htmlFor="social-status" className="font-term text-[11px] tracking-widest text-[var(--dim)]">STATUS</label>
            <select id="social-status" value={status} onChange={(e) => setStatus(e.target.value as Social["status"])} className={inputCls}>
              <option value="connected">Connected ✓</option>
              <option value="live">Live and running</option>
              <option value="manual">Manual upload</option>
              <option value="setup">SETUP PENDING</option>
              <option value="paused">Paused</option>
            </select>
          </div>
          <button type="submit" disabled={add.isPending} className="w-full rounded-xl bg-[var(--accent)] py-3 font-black text-white disabled:opacity-50">
            {add.isPending ? "Adding…" : "Add social media"}
          </button>
        </form>
      )}
    </section>
  );
}

function SocialCard({
  social,
  busy,
  onStatus,
  onDelete,
}: {
  social: Social;
  busy: boolean;
  onStatus: (status: Social["status"]) => void;
  onDelete: () => void;
}) {
  const [confirmDelete, setConfirmDelete] = useState(false);
  const st = SOCIAL_STATUS[social.status];
  const color = platformColor(social.platform);
  return (
    <article className="neon-card p-4" style={{ borderTop: `3px solid ${color}` }}>
      <div className="flex flex-wrap items-center gap-2">
        <span className="font-term text-[11px] font-bold tracking-widest" style={{ color }}>
          {social.platform.toUpperCase()}
        </span>
        <span
          className="font-term rounded px-2 py-0.5 text-[11px] font-bold"
          style={{ color: st.color, border: `1px solid ${st.color}` }}
        >
          {st.label}
        </span>
      </div>
      <h3 className="font-display mt-1.5 break-all text-lg font-black leading-snug">
        {social.handle || social.platform}
      </h3>
      {social.purpose && <p className="mt-1 text-sm text-[var(--dim)]">{social.purpose}</p>}
      {social.scheduleText && (
        <p className="font-term mt-1.5 text-xs" style={{ color: "#7db1ff" }}>{social.scheduleText}</p>
      )}
      {social.note && <p className="mt-1.5 text-xs leading-relaxed text-[var(--dim)]">{social.note}</p>}

      <div className="mt-3 flex flex-wrap gap-2">
        {social.url && (
          <a
            href={social.url}
            target="_blank"
            rel="noreferrer"
            aria-label={`${social.platform} ${social.handle} open`}
            className="inline-flex min-h-9 items-center rounded-full px-4 py-2 text-sm font-bold text-white"
            style={{ background: color === "#eef2ff" ? "#2a3a6e" : color }}
          >
            Open account ↗
          </a>
        )}
        <select
          aria-label={`${social.platform} ${social.handle} — change the status`}
          value={social.status}
          disabled={busy}
          onChange={(e) => onStatus(e.target.value as Social["status"])}
          className="rounded-full border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2 text-sm font-bold disabled:opacity-50"
        >
          <option value="connected">Connected ✓</option>
          <option value="live">Live</option>
          <option value="manual">Manual upload</option>
          <option value="setup">Setup pending</option>
          <option value="paused">Paused</option>
        </select>
      </div>

      <div className="mt-2">
        {confirmDelete ? (
          <span className="flex flex-wrap items-center gap-2 text-sm">
            Remove for sure?
            <button type="button" onClick={onDelete} className="rounded-full bg-[var(--accent)] px-3 py-1 font-bold text-white">
              Yes
            </button>
            <button type="button" onClick={() => setConfirmDelete(false)} className="rounded-full border border-[var(--border)] px-3 py-1 font-bold">
              No
            </button>
          </span>
        ) : (
          <button
            type="button"
            onClick={() => setConfirmDelete(true)}
            aria-label={`${social.platform} ${social.handle} remove`}
            className="py-1 text-xs font-bold text-[var(--dim)] underline underline-offset-4"
          >
            Remove
          </button>
        )}
      </div>
    </article>
  );
}

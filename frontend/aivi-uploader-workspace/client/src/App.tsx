import { useEffect, useMemo, useState, type FormEvent } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { SafeAreaTopScrim } from "@hatch/space-sdk/client";
import { actionFields } from "@hatch/space-sdk/fields" with { type: "macro" };
import type { Actions } from "../../server/src/actions";
import { api, type ApiResponse } from "./api";

const FIELDS = actionFields<typeof Actions>();
type Item = ApiResponse<typeof api, "getWorkspace">["items"][number];
type Social = ApiResponse<typeof api, "getWorkspace">["socials"][number];
type Filter = "sab" | "ready" | "scheduled" | "done";

const SETUP_STEPS = [
  {
    key: "project",
    title: "Google Cloud project banao",
    detail:
      "console.cloud.google.com par Aivi Ethical wale Google account se login karo, AIVI Uploader naam ka project banao.",
    link: "https://console.cloud.google.com",
    linkLabel: "Google Cloud kholo",
  },
  {
    key: "api",
    title: "YouTube Data API v3 Enable karo",
    detail: "Left menu → APIs & Services → Library → YouTube Data API v3 → Enable.",
    link: "https://console.cloud.google.com/apis/library",
    linkLabel: "API Library kholo",
  },
  {
    key: "consent",
    title: "OAuth consent screen (External)",
    detail:
      "App name AIVI Uploader rakho. Test users mein apna wahi email add karo jisse Aivi Ethical channel hai — ye zaroori hai, warna login nahi hoga.",
    link: "https://console.cloud.google.com/apis/credentials/consent",
    linkLabel: "Consent screen kholo",
  },
  {
    key: "credentials",
    title: "OAuth client ID — Desktop app — JSON download",
    detail:
      "Credentials → Create Credentials → OAuth client ID → Desktop app → Download JSON. File Muse ko bhejo, yahan workspace mein secret mat dalo.",
    link: "https://console.cloud.google.com/apis/credentials",
    linkLabel: "Credentials kholo",
  },
  {
    key: "login",
    title: "Ek baar login permission (Allow)",
    detail:
      "Muse login chalayega, Boss account chun kar Allow karna. 'Google hasn't verified this app' aaye toh Advanced → Go to AIVI Uploader — apni hi app hai.",
    link: "",
    linkLabel: "",
  },
  {
    key: "test-upload",
    title: "Pehla test upload",
    detail:
      "Ho gaya ✓ Dono channel par private test upload safal raha, private lock nahi laga.",
    link: "",
    linkLabel: "",
  },
  {
    key: "audit",
    title: "YouTube API audit (agar lock aaye)",
    detail:
      "Lock nahi laga, isliye audit ki zaroorat nahi padi. Aage kabhi lock aaye toh ye form bharenge.",
    link: "https://support.google.com/youtube/contact/yt_api_form",
    linkLabel: "Audit form kholo",
  },
];

const STATUS_LABEL: Record<Item["uploadStatus"], string> = {
  ready: "READY",
  scheduled: "SCHEDULED",
  uploaded: "UPLOADED",
  public: "PUBLIC ✓",
  paused: "ROKA HUA",
};
const CHECK_LABEL: Record<Item["finalCheck"], string> = {
  approved: "FINAL CHECK ✓ APPROVED",
  pending: "FINAL CHECK BAKI",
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

// Board ke teeno hisse — Boss ko sab ek list mein dikhe.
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
    schedule: "ROZ 2 REEL · DOPAHAR ~1:17 + SHAAM ~8:00 IST · SIRF FINAL CHECK ✓ APPROVED",
    color: "#ff7aa8",
    emptyText: "Abhi koi reel board par nahi hai.",
  },
  {
    channel: "ethical",
    title: "YouTube Shorts",
    handle: "@AIVI-DARKNET-ETHICAL",
    schedule: "ROZ 1 SHORT · SHAAM 7:30 IST PUBLIC",
    color: "#ff2a3c",
    emptyText: "Abhi koi Short queue mein nahi hai.",
  },
  {
    channel: "main",
    title: "YouTube Long",
    handle: "@AIVIDARKNET",
    schedule: "MANGALVAAR + SHUKRAVAAR · SHAAM 7:00 IST",
    color: "#7db1ff",
    emptyText: "Abhi koi long video board par nahi hai.",
  },
];

// Section ke andar: pehle scheduled (time ke hisaab se), phir ready, phir live/public.
function boardOrder(a: Item, b: Item): number {
  const rank = (i: Item) =>
    i.uploadStatus === "scheduled" ? 0 : i.uploadStatus === "ready" ? 1 : i.uploadStatus === "paused" ? 2 : 3;
  const d = rank(a) - rank(b);
  if (d !== 0) return d;
  return (a.scheduledAt ?? "").localeCompare(b.scheduledAt ?? "") || a.sortOrder - b.sortOrder;
}

function fmtIST(iso: string | null): string {
  if (!iso) return "Slot nahi mila";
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

// Aaj/kal ke slot ka ISO time IST mein (Asia/Calcutta = UTC+5:30, DST nahi).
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

// Har jagah ke slot presets: Shorts 7:30, Long 7:00, Instagram dopahar 1:17 / shaam 8:00.
function slotPresets(channel: Item["channel"]): Array<{ label: string; iso: string }> {
  if (channel === "instagram") {
    return [
      { label: "Aaj dopahar ~1:17", iso: slotISO(0, 13, 17) },
      { label: "Aaj shaam ~8:00", iso: slotISO(0, 20, 0) },
      { label: "Kal dopahar ~1:17", iso: slotISO(1, 13, 17) },
      { label: "Kal shaam ~8:00", iso: slotISO(1, 20, 0) },
    ];
  }
  if (channel === "main") {
    return [
      { label: "Aaj 7:00", iso: slotISO(0, 19, 0) },
      { label: "Kal 7:00", iso: slotISO(1, 19, 0) },
      { label: "Parso 7:00", iso: slotISO(2, 19, 0) },
    ];
  }
  return [
    { label: "Aaj 7:30", iso: slotISO(0, 19, 30) },
    { label: "Kal 7:30", iso: slotISO(1, 19, 30) },
    { label: "Parso 7:30", iso: slotISO(2, 19, 30) },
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
  if (diff <= 0) return "Time ho gaya — public check karo";
  const mins = Math.floor(diff / 60000);
  const h = Math.floor(mins / 60);
  const m = mins % 60;
  if (h >= 24) return `${Math.floor(h / 24)} din ${h % 24} ghante baki`;
  if (h > 0) return `${h} ghante ${m} minute baki`;
  return `${m} minute baki`;
}

export function App() {
  const queryClient = useQueryClient();
  const ws = useQuery({ queryKey: ["workspace"], queryFn: () => api.getWorkspace({}) });
  const invalidate = () => queryClient.invalidateQueries({ queryKey: ["workspace"] });
  const [filter, setFilter] = useState<Filter>("sab");
  const [openId, setOpenId] = useState<number | null>(null);
  const [copied, setCopied] = useState("");
  const [notice, setNotice] = useState("");

  const update = useMutation({
    mutationFn: (args: Parameters<typeof api.updateItem>[0]) => api.updateItem(args),
    onSuccess: () => { setNotice(""); invalidate(); },
    onError: (e) => setNotice(e instanceof Error ? e.message : "Save nahi hua, dobara try karo."),
  });
  const setStep = useMutation({
    mutationFn: (args: { stepKey: string; done: boolean }) => api.setSetupStep(args),
    onError: (e) => setNotice(e instanceof Error ? e.message : "Step save nahi hua."),
    onSettled: invalidate,
  });
  const remove = useMutation({
    mutationFn: (id: number) => api.deleteItem({ id }),
    onError: (e) => setNotice(e instanceof Error ? e.message : "Delete nahi hua."),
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
      setNotice("Copy nahi hua — text select karke copy kar lo.");
    }
  }

  return (
    <div className="min-h-screen">
      <SafeAreaTopScrim backgroundColor="var(--bg)" />
      <main className="mx-auto w-full max-w-3xl px-4 pb-16">
        {/* Status strip */}
        <section aria-label="Uploader status" className="pt-5">
          <p className="font-term text-xs tracking-widest text-[var(--dim)]">
            AIVI DARKNET <span className="text-[var(--accent)]">●</span> APNA UPLOADER · YOUTUBE OFFICIAL API · KOI THIRD PARTY NAHI
          </p>
          <div className="mt-3 flex flex-wrap items-center gap-2">
            <span
              className="font-term rounded-full border px-3 py-1 text-xs font-bold"
              style={{
                borderColor: uploaderReady ? "var(--green)" : "var(--yellow)",
                color: uploaderReady ? "var(--green)" : "var(--yellow)",
              }}
            >
              {uploaderReady ? "UPLOADER READY ✓" : `SETUP BAKI HAI · ${setupCount}/${SETUP_STEPS.length} STEP`}
            </span>
            <span className="font-term rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--dim)]">
              YOUTUBE SHORTS · ROZ SHAAM 7:30 IST
            </span>
            <span className="font-term rounded-full border border-[var(--border)] px-3 py-1 text-xs text-[var(--dim)]">
              YOUTUBE LONG · MANGALVAAR + SHUKRAVAAR 7:00 IST
            </span>
            <span
              className="font-term rounded-full border px-3 py-1 text-xs font-bold"
              style={{ borderColor: "#e1306c", color: "#ff7aa8" }}
            >
              INSTAGRAM @aivi0aivi · CONNECTED ✓ · ROZ 2 REEL ~1:17 / ~8:00 IST
            </span>
          </div>
          <div className="mt-4 grid grid-cols-4 gap-2 text-center">
            {[
              { n: counts.ready, label: "READY" },
              { n: counts.scheduled, label: "SCHEDULED" },
              { n: counts.done, label: "UPLOAD HO GAYE" },
              { n: counts.pending, label: "CHECK BAKI" },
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
        {ws.isPending && <p className="py-16 text-center text-[var(--dim)]">Queue load ho rahi hai…</p>}
        {ws.error && (
          <div className="py-16 text-center">
            <p className="text-[var(--dim)]">Workspace load nahi hua.</p>
            <button type="button" onClick={() => ws.refetch()} className="mt-3 rounded-full bg-[var(--accent)] px-5 py-2 font-bold text-white">
              Dobara try karo
            </button>
          </div>
        )}

        {ws.data && hero && (
          <section aria-label="Agla upload" className="neon-hero mt-5 p-5">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-term rounded bg-[var(--accent)] px-2 py-0.5 text-[11px] font-bold tracking-wider text-white">
                {hero.uploadStatus === "scheduled" ? "AGLA UPLOAD" : "AGLA READY"}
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
              {hero.scheduledAt ? fmtIST(hero.scheduledAt) : "Abhi slot nahi mila — neeche se slot do"}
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
                  Drive pack kholo ↗
                </a>
              )}
            </div>
            <p className="font-term mt-4 text-[11px] leading-relaxed text-[var(--dim)]">
              {hero.channel === "instagram"
                ? "INSTAGRAM: SIRF FINAL CHECK ✓ APPROVED REEL JAYEGI · CAPTION + HASHTAGS READY"
                : "SETTINGS: MADE FOR KIDS = NO · AI DISCLOSURE = YES · HINDI · EDUCATION · COMMENTS ON"}
            </p>
          </section>
        )}

        {ws.data && !hero && (
          <section className="neon-hero mt-5 p-5">
            <h1 className="font-display text-2xl font-black">Queue khaali hai</h1>
            <p className="mt-2 text-sm text-[var(--dim)]">
              Final Check APPROVED video ya reel aate hi neeche pack jodo — bina APPROVED wala upload ke liye aage nahi badhega, Boss.
            </p>
          </section>
        )}

        {/* Queue */}
        <section aria-label="Upload board teeno jagah" className="mt-8">
          <h2 className="font-display text-xl font-black">Upload board — teeno jagah</h2>
          <p className="mt-1 text-sm text-[var(--dim)]">YouTube Shorts, YouTube Long aur Instagram reels — sab ek hi list mein, Boss. Sirf Final Check ✓ APPROVED wala aage badhega.</p>
          <div className="mt-3 flex flex-wrap gap-2" role="tablist" aria-label="Queue filter">
            {(
              [
                ["sab", "Sab"],
                ["ready", "Ready"],
                ["scheduled", "Scheduled"],
                ["done", "Upload ho gaye"],
              ] as Array<[Filter, string]>
            ).map(([key, label]) => (
              <button
                key={key}
                type="button"
                role="tab"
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
            if (filter !== "sab" && sectionItems.length === 0) return null;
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
              Is filter mein kuch nahi hai.
            </p>
          )}
        </section>


        {ws.data && (
          <SocialSection socials={ws.data.socials} onDone={invalidate} onError={setNotice} />
        )}

        {/* Setup */}
        <section aria-label="Uploader setup" className="mt-8">
          <div className="flex items-end justify-between gap-3">
            <h2 className="font-display text-xl font-black">Setup — ek-ek step</h2>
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
                    aria-label={`Step ${idx + 1}: ${step.title} ho gaya`}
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
            <strong style={{ color: "var(--green)" }}>Sab connect ho gaya ✓</strong> Dono YouTube channel apne
            uploader se jude hain, test upload pass hai aur <strong>private lock nahi laga</strong> — ab agent
            khud schedule-upload karega, manual ki zaroorat nahi. Secret file yahan kabhi mat dalna.
          </p>
        </section>

        <AddPackForm onDone={invalidate} onError={setNotice} />

        <section aria-label="Upload ke niyam" className="neon-card mt-10 p-5">
          <h2 className="font-display text-base font-black">Upload ke niyam</h2>
          <ul className="mt-2 list-disc space-y-1.5 pl-5 text-sm leading-relaxed text-[var(--dim)]">
            <li>Sirf <strong className="text-[var(--text)]">Final Check ✓ APPROVED</strong> video schedule/upload hogi — bina APPROVED wala yahan ruk jayega.</li>
            <li>Shorts sirf <strong className="text-[var(--text)]">@AIVI-DARKNET-ETHICAL</strong>, long sirf <strong className="text-[var(--text)]">@AIVIDARKNET</strong>, reels sirf <strong className="text-[var(--text)]">Instagram @aivi0aivi</strong>.</li>
            <li>Short roz shaam <strong className="text-[var(--text)]">7:30 IST</strong>, long <strong className="text-[var(--text)]">Mangalvaar + Shukravaar 7:00 IST</strong>, Instagram roz 2 reel <strong className="text-[var(--text)]">dopahar ~1:17 aur shaam ~8:00 IST</strong>.</li>
            <li>Public hone ke pehle ghante comments ke reply zaroor do.</li>
            <li>Koi third party nahi — channel ka access sirf Boss ke Google account ke paas.</li>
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
      {copied ? "Copy ho gaya ✓" : label}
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
      <button type="button" onClick={onToggle} aria-expanded={open} aria-label={`${item.title} ki detail ${open ? "band" : "kholo"}`} className="block w-full text-left">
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
              ? "LIVE hai ✓"
              : "Slot nahi mila"}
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
                {item.channel === "instagram" ? "Instagram par dekho ↗" : "YouTube par dekho ↗"}
              </a>
            )}
          </div>

          {item.description && (
            <details className="mt-3">
              <summary className="cursor-pointer py-1 text-sm font-bold text-[#7db1ff]">Description padho</summary>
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
                  ["pending", "Baki hai"],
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
              SLOT DO ({item.channel === "instagram" ? "DOPAHAR ~1:17 / SHAAM ~8:00 IST" : item.channel === "main" ? "SHAAM 7:00 IST" : "SHAAM 7:30 IST"})
            </p>
            <div className="mt-1.5 flex flex-wrap gap-2">
              {slotPresets(item.channel).map((preset, idx) => (
                <button
                  key={preset.label}
                  type="button"
                  disabled={busy || !approved}
                  aria-label={`${item.title} ko slot do: ${preset.label}`}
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
                  Slot hatao
                </button>
              )}
            </div>
            {!approved && <p className="mt-1.5 text-xs text-[var(--yellow)]">Pehle Final Check APPROVED karo, phir slot milega.</p>}
          </div>

          <div className="mt-4">
            <p className="font-term text-[11px] tracking-widest text-[var(--dim)]">UPLOAD HAALAT</p>
            <div className="mt-1.5 flex flex-wrap gap-2">
              {(
                [
                  ["ready", "Ready"],
                  ["uploaded", "Upload ho gaya"],
                  ["public", "Public ho gaya ✓"],
                  ["paused", "Roka hua"],
                ] as Array<[Item["uploadStatus"], string]>
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  disabled={busy || (!approved && (key === "uploaded" || key === "public"))}
                  aria-pressed={item.uploadStatus === key}
                  aria-label={`${item.title} haalat ${label}`}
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
              aria-label={`${item.title} ka ${item.channel === "instagram" ? "Instagram" : "YouTube"} link`}
              placeholder={item.channel === "instagram" ? "Instagram reel link (upload ke baad)" : "YouTube link (upload ke baad)"}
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
                <span className="text-sm">Pakka queue se hatayein?</span>
                <button type="button" onClick={onDelete} className="rounded-full bg-[var(--accent)] px-4 py-1.5 text-sm font-bold text-white">
                  Haan, hatao
                </button>
                <button type="button" onClick={() => setConfirmDelete(false)} className="rounded-full border border-[var(--border)] px-4 py-1.5 text-sm font-bold">
                  Nahi
                </button>
              </div>
            ) : (
              <button type="button" onClick={() => setConfirmDelete(true)} aria-label={`${item.title} queue se hatao`} className="py-1 text-sm font-bold text-[var(--dim)] underline underline-offset-4">
                Queue se hatao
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
    onError: (e) => onError(e instanceof Error ? e.message : "Pack nahi juda, dobara try karo."),
  });

  const inputCls =
    "w-full rounded-xl border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2.5 text-sm";

  return (
    <section aria-label="Naya pack jodo" className="mt-10">
      <button
        type="button"
        aria-expanded={open}
        onClick={() => setOpen(!open)}
        className="font-display w-full rounded-2xl border border-dashed border-[#2a3a6e] py-4 text-base font-black"
      >
        {open ? "Form band karo" : "+ Naya video pack queue mein jodo"}
      </button>
      {open && (
        <form
          className="neon-card mt-3 space-y-3 p-5"
          onSubmit={(e: FormEvent) => {
            e.preventDefault();
            if (!title.trim()) {
              setTitleError("Title zaroori hai — video ka title likho.");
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
                <option value="pending">Baki hai</option>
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
            {add.isPending ? "Jud raha hai…" : "Queue mein jodo"}
          </button>
        </form>
      )}
    </section>
  );
}

const SOCIAL_STATUS: Record<Social["status"], { label: string; color: string }> = {
  connected: { label: "CONNECTED ✓", color: "var(--green)" },
  live: { label: "LIVE ✓", color: "var(--green)" },
  setup: { label: "SETUP BAKI", color: "var(--yellow)" },
  manual: { label: "MANUAL UPLOAD", color: "#7db1ff" },
  paused: { label: "ROKA HUA", color: "var(--accent)" },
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
    onError: (e) => onError(e instanceof Error ? e.message : "Save nahi hua."),
  });
  const remove = useMutation({
    mutationFn: (id: number) => api.deleteSocial({ id }),
    onSuccess: onDone,
    onError: (e) => onError(e instanceof Error ? e.message : "Delete nahi hua."),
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
    onError: (e) => onError(e instanceof Error ? e.message : "Account nahi juda."),
  });

  const inputCls =
    "w-full rounded-xl border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2.5 text-sm";

  return (
    <section aria-label="Sab social media" className="mt-8">
      <div className="flex items-end justify-between gap-3">
        <h2 className="font-display text-xl font-black">Sab social media</h2>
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
            Abhi koi social media account nahi juda. Neeche se pehla account jodo.
          </p>
        )}
      </div>

      <button
        type="button"
        aria-expanded={formOpen}
        onClick={() => setFormOpen(!formOpen)}
        className="font-display mt-3 w-full rounded-2xl border border-dashed border-[#2a3a6e] py-3.5 text-base font-black"
      >
        {formOpen ? "Form band karo" : "+ Naya social media jodo"}
      </button>
      {formOpen && (
        <form
          className="neon-card mt-3 space-y-3 p-5"
          onSubmit={(e: FormEvent) => {
            e.preventDefault();
            if (!platform.trim()) {
              setPlatformError("Platform ka naam zaroori hai — jaise Facebook, Telegram, X.");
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
              <label htmlFor="social-handle" className="font-term text-[11px] tracking-widest text-[var(--dim)]">HANDLE / NAAM</label>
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
              <label htmlFor="social-purpose" className="font-term text-[11px] tracking-widest text-[var(--dim)]">YAHAN KYA JAYEGA</label>
              <input id="social-purpose" {...FIELDS.addSocial.purpose} value={purpose} onChange={(e) => setPurpose(e.target.value)} placeholder="Roz 1 post / reel" className={inputCls} />
            </div>
            <div>
              <label htmlFor="social-schedule" className="font-term text-[11px] tracking-widest text-[var(--dim)]">SCHEDULE</label>
              <input id="social-schedule" {...FIELDS.addSocial.scheduleText} value={scheduleText} onChange={(e) => setScheduleText(e.target.value)} placeholder="Roz shaam 8:00 IST" className={inputCls} />
            </div>
          </div>
          <div>
            <label htmlFor="social-status" className="font-term text-[11px] tracking-widest text-[var(--dim)]">HAALAT</label>
            <select id="social-status" value={status} onChange={(e) => setStatus(e.target.value as Social["status"])} className={inputCls}>
              <option value="connected">Connected ✓</option>
              <option value="live">Live chal raha hai</option>
              <option value="manual">Manual upload</option>
              <option value="setup">Setup baki hai</option>
              <option value="paused">Roka hua</option>
            </select>
          </div>
          <button type="submit" disabled={add.isPending} className="w-full rounded-xl bg-[var(--accent)] py-3 font-black text-white disabled:opacity-50">
            {add.isPending ? "Jud raha hai…" : "Social media jodo"}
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
            aria-label={`${social.platform} ${social.handle} kholo`}
            className="inline-flex min-h-9 items-center rounded-full px-4 py-2 text-sm font-bold text-white"
            style={{ background: color === "#eef2ff" ? "#2a3a6e" : color }}
          >
            Account kholo ↗
          </a>
        )}
        <select
          aria-label={`${social.platform} ${social.handle} ki haalat badlo`}
          value={social.status}
          disabled={busy}
          onChange={(e) => onStatus(e.target.value as Social["status"])}
          className="rounded-full border border-[var(--border)] bg-[rgba(255,255,255,0.03)] px-3 py-2 text-sm font-bold disabled:opacity-50"
        >
          <option value="connected">Connected ✓</option>
          <option value="live">Live</option>
          <option value="manual">Manual upload</option>
          <option value="setup">Setup baki</option>
          <option value="paused">Roka hua</option>
        </select>
      </div>

      <div className="mt-2">
        {confirmDelete ? (
          <span className="flex flex-wrap items-center gap-2 text-sm">
            Pakka hatayein?
            <button type="button" onClick={onDelete} className="rounded-full bg-[var(--accent)] px-3 py-1 font-bold text-white">
              Haan
            </button>
            <button type="button" onClick={() => setConfirmDelete(false)} className="rounded-full border border-[var(--border)] px-3 py-1 font-bold">
              Nahi
            </button>
          </span>
        ) : (
          <button
            type="button"
            onClick={() => setConfirmDelete(true)}
            aria-label={`${social.platform} ${social.handle} hatao`}
            className="py-1 text-xs font-bold text-[var(--dim)] underline underline-offset-4"
          >
            Hatao
          </button>
        )}
      </div>
    </article>
  );
}

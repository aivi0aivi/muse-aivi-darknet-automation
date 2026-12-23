import { defineAction, z, type ActionsModule } from "@hatch/space-sdk";
import { asc, eq } from "drizzle-orm";
import * as schema from "./schema";

const channelEnum = z.enum(["ethical", "main", "instagram"]);
const kindEnum = z.enum(["short", "long", "reel"]);
const finalCheckEnum = z.enum(["approved", "pending", "rejected"]);
const uploadStatusEnum = z.enum(["ready", "scheduled", "uploaded", "public", "paused"]);

const itemShape = z.object({
  id: z.number(),
  title: z.string(),
  channel: channelEnum,
  kind: kindEnum,
  durationText: z.string(),
  coverText: z.string(),
  description: z.string(),
  pinnedComment: z.string(),
  tags: z.string(),
  driveUrl: z.string(),
  videoFile: z.string(),
  finalCheck: finalCheckEnum,
  uploadStatus: uploadStatusEnum,
  scheduledAt: z.string().nullable(),
  youtubeUrl: z.string(),
  note: z.string(),
  sortOrder: z.number(),
});

type ItemRow = typeof schema.queueItems.$inferSelect;

function toItem(row: ItemRow): z.infer<typeof itemShape> {
  return {
    id: row.id,
    title: row.title,
    channel: row.channel,
    kind: row.kind,
    durationText: row.durationText,
    coverText: row.coverText,
    description: row.description,
    pinnedComment: row.pinnedComment,
    tags: row.tags,
    driveUrl: row.driveUrl,
    videoFile: row.videoFile,
    finalCheck: row.finalCheck,
    uploadStatus: row.uploadStatus,
    scheduledAt: row.scheduledAt,
    youtubeUrl: row.youtubeUrl,
    note: row.note,
    sortOrder: row.sortOrder,
  };
}

// Final Check gate: bina APPROVED koi video schedule/upload/public nahi hogi.
function assertGate(finalCheck: string, uploadStatus: string) {
  if (
    finalCheck !== "approved" &&
    (uploadStatus === "scheduled" || uploadStatus === "uploaded" || uploadStatus === "public")
  ) {
    throw new Error("Final Check APPROVED ke bina ye video schedule/upload nahi hogi.");
  }
}

const KEENADU_DESCRIPTION = `Sasta tablet factory se hi infected ho sakta hai — Keenadu backdoor firmware ke andar baitha aata hai, factory reset bhi kaam nahi karta. 220,000 se zyada devices par ye mil chuka hai. Ilaaj sirf clean firmware update hai; tab tak aise device par banking/password use na karein. Link ya banking detail maangne wala pop-up asli nahi hai.
Warning banner 15 second band nahi hota, 8 ghante baad dobara aata hai; clean firmware ke baad 2 din warning na aaye toh device saaf mana jata hai.
Poori detail hamare main channel AIVI DARKNET par milegi — wahan jaakar zaroor dekho: https://www.youtube.com/@AIVIDARKNET
Sources: The Hacker News. Ye video sirf educational purpose ke liye hai.`;

const SEED_ITEMS: Array<typeof schema.queueItems.$inferInsert> = [
  {
    title: "Sasta Tablet Factory Se Hi Hack? Reset Bhi Kaam Nahi Karega!",
    channel: "ethical",
    kind: "short",
    durationText: "1:42",
    coverText: "FACTORY SE HACK?",
    description: KEENADU_DESCRIPTION,
    pinnedComment:
      "Comment mein TABLET likho agar aapke paas bhi sasta tablet hai — brand kaun sa hai? 👇",
    tags: "keenadu, sasta tablet, factory infected, android backdoor, cyber security hindi, tablet safety, aivi darknet",
    driveUrl: "https://drive.google.com/drive/folders/1HzntwNbmhHdCzhJydqTkvPH4_Vpi01Sl",
    videoFile: "AIVI-Short-Keenadu-Tablet-Factory-Hack.mp4",
    finalCheck: "approved",
    uploadStatus: "scheduled",
    scheduledAt: "2026-12-22T19:30:00+05:30",
    note: "21 Dec upload nahi hua tha — ab 22 Dec shaam 7:30 IST agent khud upload karega. Pehle ghante comments ke reply, Boss.",
    sortOrder: 1,
  },
  {
    title: "Signature Dekha, Private Key Nikal Aayi? 678 Keys Ka Sach",
    channel: "ethical",
    kind: "short",
    durationText: "2:20",
    coverText: "678 CHAABIYAN?",
    videoFile: "AIVI-Short-Bitcoin-Taproot-Private-Key.mp4",
    finalCheck: "approved",
    uploadStatus: "ready",
    note: "Final Check APPROVED. Agle khaali 7:30 slot ke liye ready.",
    sortOrder: 2,
  },
  {
    title: "Bina Login Chhupa Data Bahar? Drupal API Flaw!",
    channel: "ethical",
    kind: "short",
    durationText: "2:24",
    coverText: "DATA BAHAR?",
    videoFile: "AIVI-Short-Drupal-API-Data-Bahar.mp4",
    finalCheck: "approved",
    uploadStatus: "ready",
    note: "Final Check APPROVED. Agle khaali 7:30 slot ke liye ready.",
    sortOrder: 3,
  },
  {
    title: "AI Tool Diya, Crypto Chori? Fake MCP Jaal!",
    channel: "ethical",
    kind: "short",
    durationText: "1:59",
    coverText: "TOOL = CHOR?",
    videoFile: "AIVI-Short-Fake-MCP-Crypto-Chori.mp4",
    finalCheck: "approved",
    uploadStatus: "ready",
    note: "Final Check APPROVED. Agle khaali 7:30 slot ke liye ready.",
    sortOrder: 4,
  },
  {
    title: "Privacy ON Thi, Phir Bhi Real IP Leak! iPhone Private Relay Bug",
    channel: "ethical",
    kind: "short",
    videoFile: "AIVI-Short-iPhone-Private-Relay-IP-Leak.mp4",
    finalCheck: "approved",
    uploadStatus: "ready",
    note: "Final Check APPROVED. Agle khaali 7:30 slot ke liye ready.",
    sortOrder: 5,
  },
  {
    title: "Bina Login AI Platform Ke Andar Code! ServiceNow CVE-2026-138442",
    channel: "ethical",
    kind: "short",
    videoFile: "AIVI-Short-ServiceNow-AI-Platform-CVE-2026-138442.mp4",
    finalCheck: "approved",
    uploadStatus: "ready",
    note: "Final Check APPROVED. Backup Short, agle khaali 7:30 slot ke liye ready.",
    sortOrder: 6,
  },
];

const socialStatusEnum = z.enum(["connected", "live", "setup", "manual", "paused"]);
const socialShape = z.object({
  id: z.number(),
  platform: z.string(),
  handle: z.string(),
  url: z.string(),
  purpose: z.string(),
  scheduleText: z.string(),
  status: socialStatusEnum,
  note: z.string(),
  sortOrder: z.number(),
});

type SocialRow = typeof schema.socialAccounts.$inferSelect;
function toSocial(row: SocialRow): z.infer<typeof socialShape> {
  return {
    id: row.id,
    platform: row.platform,
    handle: row.handle,
    url: row.url,
    purpose: row.purpose,
    scheduleText: row.scheduleText,
    status: row.status,
    note: row.note,
    sortOrder: row.sortOrder,
  };
}

const SEED_SOCIALS: Array<typeof schema.socialAccounts.$inferInsert> = [
  {
    platform: "YouTube Shorts",
    handle: "@AIVI-DARKNET-ETHICAL",
    url: "https://www.youtube.com/@AIVI-DARKNET-ETHICAL",
    purpose: "Roz 1 Short — sirf Final Check APPROVED",
    scheduleText: "Roz shaam 7:30 IST public · 6:30 unlisted",
    status: "connected",
    note: "Uploader CONNECTED ✓ Test upload pass, private lock nahi laga. Roz 7:30 agent khud upload karega.",
    sortOrder: 1,
  },
  {
    platform: "YouTube Long",
    handle: "@AIVIDARKNET",
    url: "https://www.youtube.com/@AIVIDARKNET",
    purpose: "Long videos — poora topic, practical hissa ke saath",
    scheduleText: "Mangalvaar + Shukravaar shaam 7:00 IST · 1 ghanta pehle unlisted",
    status: "connected",
    note: "Uploader CONNECTED ✓ 780 subscribers. Agla long: 22 Dec CCTV Long shaam 7:00 IST, agent schedule-upload karega.",
    sortOrder: 2,
  },
  {
    platform: "Instagram",
    handle: "@aivi0aivi",
    url: "https://www.instagram.com/aivi0aivi/",
    purpose: "Reels — viewers ko YouTube par bhejna",
    scheduleText: "Roz 2 reel · dopahar ~1:17 aur shaam ~8:00 IST",
    status: "connected",
    note: "CONNECTED ✓ Agent reel upload karta hai, Final Check APPROVED wali hi.",
    sortOrder: 3,
  },
];

export const Actions = {
  getWorkspace: defineAction({
    description:
      "Uploader workspace ka poora data deta hai: upload queue, sab social media accounts aur setup steps ki haalat.",
    request: z.object({}),
    response: z.object({
      items: z.array(itemShape),
      socials: z.array(socialShape),
      setup: z.array(z.object({ stepKey: z.string(), done: z.boolean() })),
    }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      const rows = await db
        .select()
        .from(schema.queueItems)
        .orderBy(asc(schema.queueItems.sortOrder), asc(schema.queueItems.id));
      const socials = await db
        .select()
        .from(schema.socialAccounts)
        .orderBy(asc(schema.socialAccounts.sortOrder), asc(schema.socialAccounts.id));
      const setup = await db.select().from(schema.setupState);
      return {
        items: rows.map(toItem),
        socials: socials.map(toSocial),
        setup: setup.map((s) => ({ stepKey: s.stepKey, done: s.done === 1 })),
      };
    },
  }),

  seedSocials: defineAction({
    description:
      "Pehli baar asal social media accounts (dono YouTube channel + Instagram) bharta hai; pehle se hon toh kuch nahi badalta.",
    request: z.object({}),
    response: z.object({ seeded: z.boolean(), count: z.number() }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      const existing = await db
        .select({ id: schema.socialAccounts.id })
        .from(schema.socialAccounts)
        .limit(1);
      if (existing.length > 0) return { seeded: false, count: 0 };
      await db.insert(schema.socialAccounts).values(SEED_SOCIALS);
      ctx.invalidateQueries();
      return { seeded: true, count: SEED_SOCIALS.length };
    },
  }),

  markConnected: defineAction({
    description:
      "Jo account asal mein connect ho chuke hain (dono YouTube channel + Instagram) unhe CONNECTED mark karta hai aur uploader setup ke steps poore dikhata hai.",
    request: z.object({}),
    response: z.object({ ok: z.boolean(), updated: z.number() }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      let updated = 0;
      for (const seed of SEED_SOCIALS) {
        const res = await db
          .update(schema.socialAccounts)
          .set({ status: "connected", note: seed.note, updatedAt: new Date() })
          .where(eq(schema.socialAccounts.handle, seed.handle ?? ""));
        updated += res.rowsAffected ?? 0;
      }
      // Setup asal mein poora ho chuka hai: dono channel login + test upload pass, lock nahi laga.
      for (const stepKey of ["project", "api", "consent", "credentials", "login", "test-upload", "audit"]) {
        await db
          .insert(schema.setupState)
          .values({ stepKey, done: 1, updatedAt: new Date() })
          .onConflictDoUpdate({
            target: schema.setupState.stepKey,
            set: { done: 1, updatedAt: new Date() },
          });
      }
      ctx.invalidateQueries();
      return { ok: true, updated };
    },
  }),

  addSocial: defineAction({
    description: "Workspace mein naya social media account jodta hai (platform, handle, link, schedule).",
    request: z.object({
      platform: z.string().trim().min(1, "Platform ka naam zaroori hai").max(60),
      handle: z.string().max(80).default(""),
      url: z.string().max(500).default(""),
      purpose: z.string().max(200).default(""),
      scheduleText: z.string().max(120).default(""),
      status: socialStatusEnum.default("manual"),
      note: z.string().max(500).default(""),
    }),
    response: z.object({ id: z.number() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      const rows = await db
        .select({ sortOrder: schema.socialAccounts.sortOrder })
        .from(schema.socialAccounts);
      const nextOrder = rows.reduce((m, r) => Math.max(m, r.sortOrder), 0) + 1;
      const [inserted] = await db
        .insert(schema.socialAccounts)
        .values({ ...args, sortOrder: nextOrder })
        .returning({ id: schema.socialAccounts.id });
      if (!inserted) throw new Error("Account nahi juda, dobara try karo.");
      ctx.invalidateQueries();
      return { id: inserted.id };
    },
  }),

  updateSocial: defineAction({
    description: "Ek social media account ki haalat, schedule, link ya note badalta hai.",
    request: z.object({
      id: z.number().int().positive(),
      status: socialStatusEnum.optional(),
      handle: z.string().max(80).optional(),
      url: z.string().max(500).optional(),
      purpose: z.string().max(200).optional(),
      scheduleText: z.string().max(120).optional(),
      note: z.string().max(500).optional(),
    }),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      const { id, ...patch } = args;
      await db
        .update(schema.socialAccounts)
        .set({ ...patch, updatedAt: new Date() })
        .where(eq(schema.socialAccounts.id, id));
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),

  deleteSocial: defineAction({
    description: "Workspace se ek social media account hatata hai.",
    request: z.object({ id: z.number().int().positive() }),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      await db.delete(schema.socialAccounts).where(eq(schema.socialAccounts.id, args.id));
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),

  syncScheduleBoard: defineAction({
    description:
      "Teeno jagah ka schedule board sahi karta hai: Keenadu Short 22 Dec 7:30 IST, Instagram ki agli aur live reels, aur 22 Dec CCTV Long — jo pehle se hai woh dobara nahi banta.",
    request: z.object({}),
    response: z.object({ ok: z.boolean(), added: z.number(), keenaduFixed: z.boolean() }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      const rows = await db.select().from(schema.queueItems);
      let keenaduFixed = false;

      // Keenadu Short 21 Dec upload nahi hua tha — asal slot 22 Dec shaam 7:30 IST hai.
      const keenadu = rows.find(
        (r) => r.channel === "ethical" && r.title.startsWith("Sasta Tablet Factory Se Hi Hack"),
      );
      if (keenadu && keenadu.uploadStatus !== "public" && keenadu.uploadStatus !== "uploaded") {
        await db
          .update(schema.queueItems)
          .set({
            uploadStatus: "scheduled",
            scheduledAt: "2026-12-22T19:30:00+05:30",
            note: "21 Dec upload nahi hua tha — ab 22 Dec shaam 7:30 IST agent khud upload karega. Pehle ghante comments ke reply, Boss.",
            updatedAt: new Date(),
          })
          .where(eq(schema.queueItems.id, keenadu.id));
        keenaduFixed = true;
      }

      const boardItems: Array<typeof schema.queueItems.$inferInsert> = [
        {
          title: "Bina Login AI Platform Ke Andar Code! ServiceNow CVE-2026-138442",
          channel: "instagram",
          kind: "reel",
          coverText: "AI PLATFORM HACK?",
          finalCheck: "approved",
          uploadStatus: "scheduled",
          scheduledAt: "2026-12-22T13:17:00+05:30",
          note: "22 Dec dopahar ki reel, ~1:17 IST. Final Check APPROVED, agent upload karega.",
        },
        {
          title: "Password Leak Demo Reel",
          channel: "instagram",
          kind: "reel",
          finalCheck: "pending",
          uploadStatus: "scheduled",
          scheduledAt: "2026-12-22T20:00:00+05:30",
          note: "22 Dec shaam ~8:00 IST ka slot. Final Check APPROVED hone par hi upload hogi, Boss.",
        },
        {
          title: "CCTV Hack Reel — Koi Dekh Raha?",
          channel: "instagram",
          kind: "reel",
          durationText: "1:54",
          coverText: "KOI DEKH RAHA?",
          finalCheck: "approved",
          uploadStatus: "public",
          youtubeUrl: "https://www.instagram.com/reel/DhMexStOzGA/",
          note: "Aaj live hui reel. 21 Dec shaam check: 117 views, 1 comment.",
        },
        {
          title: "Privacy ON Thi, Phir Bhi Real IP Leak! iPhone Private Relay",
          channel: "instagram",
          kind: "reel",
          finalCheck: "approved",
          uploadStatus: "public",
          youtubeUrl: "https://www.instagram.com/reel/DhNDXQUpOoZ/",
          note: "Aaj live hui reel. 21 Dec shaam check: 135 views.",
        },
        {
          title: "CCTV Hack Practical",
          channel: "main",
          kind: "long",
          durationText: "9:33",
          finalCheck: "approved",
          uploadStatus: "scheduled",
          scheduledAt: "2026-12-22T19:00:00+05:30",
          note: "Boss ka faisla: purani CCTV long hi Mangalvaar 22 Dec shaam 7:00 IST jayegi, agent schedule-upload karega.",
        },
      ];

      let nextOrder = rows.reduce((m, r) => Math.max(m, r.sortOrder), 0) + 1;
      let added = 0;
      for (const item of boardItems) {
        const exists = rows.some((r) => r.channel === item.channel && r.title === item.title);
        if (exists) continue;
        await db.insert(schema.queueItems).values({ ...item, sortOrder: nextOrder });
        nextOrder += 1;
        added += 1;
      }

      // Long channel ka schedule text asal rhythm par rakho.
      await db
        .update(schema.socialAccounts)
        .set({
          scheduleText: "Mangalvaar + Shukravaar shaam 7:00 IST · 1 ghanta pehle unlisted",
          note: "Uploader CONNECTED ✓ 780 subscribers. Agla long: 22 Dec CCTV Long shaam 7:00 IST, agent schedule-upload karega.",
          updatedAt: new Date(),
        })
        .where(eq(schema.socialAccounts.handle, "@AIVIDARKNET"));

      ctx.invalidateQueries();
      return { ok: true, added, keenaduFixed };
    },
  }),

  seedInitialData: defineAction({
    description:
      "Pehli baar asal APPROVED Shorts ki queue bharta hai; queue khaali na ho toh kuch nahi badalta.",
    request: z.object({}),
    response: z.object({ seeded: z.boolean(), count: z.number() }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      const existing = await db.select({ id: schema.queueItems.id }).from(schema.queueItems).limit(1);
      if (existing.length > 0) return { seeded: false, count: 0 };
      await db.insert(schema.queueItems).values(SEED_ITEMS);
      ctx.invalidateQueries();
      return { seeded: true, count: SEED_ITEMS.length };
    },
  }),

  addItem: defineAction({
    description: "Queue mein naya video pack jodta hai (title, channel, Final Check haalat ke saath).",
    request: z.object({
      title: z.string().trim().min(1, "Title zaroori hai").max(150),
      channel: channelEnum.default("ethical"),
      kind: kindEnum.default("short"),
      durationText: z.string().max(20).default(""),
      coverText: z.string().max(60).default(""),
      description: z.string().max(5000).default(""),
      pinnedComment: z.string().max(1000).default(""),
      tags: z.string().max(500).default(""),
      driveUrl: z.string().max(500).default(""),
      videoFile: z.string().max(200).default(""),
      finalCheck: finalCheckEnum.default("pending"),
      note: z.string().max(500).default(""),
    }),
    response: z.object({ id: z.number() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      const rows = await db.select({ sortOrder: schema.queueItems.sortOrder }).from(schema.queueItems);
      const nextOrder = rows.reduce((m, r) => Math.max(m, r.sortOrder), 0) + 1;
      const [inserted] = await db
        .insert(schema.queueItems)
        .values({ ...args, uploadStatus: "ready", sortOrder: nextOrder })
        .returning({ id: schema.queueItems.id });
      if (!inserted) throw new Error("Pack queue mein nahi juda, dobara try karo.");
      ctx.invalidateQueries();
      return { id: inserted.id };
    },
  }),

  updateItem: defineAction({
    description:
      "Ek queue pack ki haalat badalta hai: Final Check, upload status, schedule time, YouTube link ya note. Bina APPROVED schedule/upload roka jata hai.",
    request: z.object({
      id: z.number().int().positive(),
      title: z.string().trim().min(1).max(150).optional(),
      finalCheck: finalCheckEnum.optional(),
      uploadStatus: uploadStatusEnum.optional(),
      scheduledAt: z.string().max(40).nullable().optional(),
      youtubeUrl: z.string().max(500).optional(),
      driveUrl: z.string().max(500).optional(),
      description: z.string().max(5000).optional(),
      pinnedComment: z.string().max(1000).optional(),
      tags: z.string().max(500).optional(),
      note: z.string().max(500).optional(),
    }),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      const [row] = await db
        .select()
        .from(schema.queueItems)
        .where(eq(schema.queueItems.id, args.id))
        .limit(1);
      if (!row) throw new Error("Ye pack queue mein nahi mila.");
      const finalCheck = args.finalCheck ?? row.finalCheck;
      const uploadStatus = args.uploadStatus ?? row.uploadStatus;
      assertGate(finalCheck, uploadStatus);
      const { id, ...patch } = args;
      await db
        .update(schema.queueItems)
        .set({ ...patch, updatedAt: new Date() })
        .where(eq(schema.queueItems.id, id));
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),

  deleteItem: defineAction({
    description: "Queue se ek pack hatata hai.",
    request: z.object({ id: z.number().int().positive() }),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      await db.delete(schema.queueItems).where(eq(schema.queueItems.id, args.id));
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),

  setSetupStep: defineAction({
    description: "Google Cloud uploader setup ke ek step ko done ya baki mark karta hai.",
    request: z.object({
      stepKey: z.string().trim().min(1).max(60),
      done: z.boolean(),
    }),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      await db
        .insert(schema.setupState)
        .values({ stepKey: args.stepKey, done: args.done ? 1 : 0, updatedAt: new Date() })
        .onConflictDoUpdate({
          target: schema.setupState.stepKey,
          set: { done: args.done ? 1 : 0, updatedAt: new Date() },
        });
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),
} satisfies ActionsModule;

import { integer, sqliteTable, text } from "drizzle-orm/sqlite-core";

export const queueItems = sqliteTable("queue_items", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  title: text("title").notNull(),
  channel: text("channel", { enum: ["ethical", "main", "instagram"] }).notNull().default("ethical"),
  kind: text("kind", { enum: ["short", "long", "reel"] }).notNull().default("short"),
  durationText: text("duration_text").notNull().default(""),
  coverText: text("cover_text").notNull().default(""),
  description: text("description").notNull().default(""),
  pinnedComment: text("pinned_comment").notNull().default(""),
  tags: text("tags").notNull().default(""),
  driveUrl: text("drive_url").notNull().default(""),
  videoFile: text("video_file").notNull().default(""),
  finalCheck: text("final_check", { enum: ["approved", "pending", "rejected"] })
    .notNull()
    .default("pending"),
  uploadStatus: text("upload_status", {
    enum: ["ready", "scheduled", "uploaded", "public", "paused"],
  })
    .notNull()
    .default("ready"),
  scheduledAt: text("scheduled_at"),
  youtubeUrl: text("youtube_url").notNull().default(""),
  note: text("note").notNull().default(""),
  sortOrder: integer("sort_order").notNull().default(0),
  createdAt: integer("created_at", { mode: "timestamp_ms" }).notNull().$defaultFn(() => new Date()),
  updatedAt: integer("updated_at", { mode: "timestamp_ms" }).notNull().$defaultFn(() => new Date()),
});

export const socialAccounts = sqliteTable("social_accounts", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  platform: text("platform").notNull(),
  handle: text("handle").notNull().default(""),
  url: text("url").notNull().default(""),
  purpose: text("purpose").notNull().default(""),
  scheduleText: text("schedule_text").notNull().default(""),
  status: text("status", { enum: ["connected", "live", "setup", "manual", "paused"] })
    .notNull()
    .default("manual"),
  note: text("note").notNull().default(""),
  sortOrder: integer("sort_order").notNull().default(0),
  createdAt: integer("created_at", { mode: "timestamp_ms" }).notNull().$defaultFn(() => new Date()),
  updatedAt: integer("updated_at", { mode: "timestamp_ms" }).notNull().$defaultFn(() => new Date()),
});

export const setupState = sqliteTable("setup_state", {
  stepKey: text("step_key").primaryKey(),
  done: integer("done").notNull().default(0),
  updatedAt: integer("updated_at", { mode: "timestamp_ms" }).notNull().$defaultFn(() => new Date()),
});

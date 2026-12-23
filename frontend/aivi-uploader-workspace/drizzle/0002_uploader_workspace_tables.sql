DROP TABLE IF EXISTS entry_details;
--> statement-breakpoint
DROP TABLE IF EXISTS entries;
--> statement-breakpoint
CREATE TABLE queue_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  channel TEXT NOT NULL DEFAULT 'ethical',
  kind TEXT NOT NULL DEFAULT 'short',
  duration_text TEXT NOT NULL DEFAULT '',
  cover_text TEXT NOT NULL DEFAULT '',
  description TEXT NOT NULL DEFAULT '',
  pinned_comment TEXT NOT NULL DEFAULT '',
  tags TEXT NOT NULL DEFAULT '',
  drive_url TEXT NOT NULL DEFAULT '',
  video_file TEXT NOT NULL DEFAULT '',
  final_check TEXT NOT NULL DEFAULT 'pending',
  upload_status TEXT NOT NULL DEFAULT 'ready',
  scheduled_at TEXT,
  youtube_url TEXT NOT NULL DEFAULT '',
  note TEXT NOT NULL DEFAULT '',
  sort_order INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);
--> statement-breakpoint
CREATE TABLE setup_state (
  step_key TEXT PRIMARY KEY,
  done INTEGER NOT NULL DEFAULT 0,
  updated_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY,
    child_name TEXT NOT NULL COLLATE NOCASE,
    check_in TEXT NOT NULL,
    temperature_f REAL NOT NULL,
    check_out TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS one_open_checkin_per_child
ON attendance (child_name)
WHERE check_out IS NULL;
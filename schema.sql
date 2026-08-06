DROP TABLE IF EXISTS majors;

CREATE TABLE majors (
    rank                INTEGER,
    major_code          INTEGER PRIMARY KEY,
    major               TEXT NOT NULL,
    major_category      TEXT NOT NULL,
    is_stem             INTEGER NOT NULL,
    total               INTEGER NOT NULL,
    men                 INTEGER NOT NULL,
    women               INTEGER NOT NULL,
    share_women         REAL,
    employed            INTEGER,
    employment_rate     REAL,
    unemployment_rate   REAL,
    median              INTEGER,
    p25th               INTEGER,
    p75th               INTEGER,
    low_wage_share      REAL
);

CREATE INDEX idx_major_category ON majors(major_category);
CREATE INDEX idx_is_stem ON majors(is_stem);

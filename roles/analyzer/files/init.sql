CREATE TABLE IF NOT EXISTS security_events (
    id SERIAL PRIMARY KEY,
    event_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    source_ip VARCHAR(45) NOT NULL,
    service VARCHAR(50) NOT NULL,
    target_path VARCHAR(255),
    username VARCHAR(100),
    password VARCHAR(100),
    country_code VARCHAR(10) DEFAULT 'UNKNOWN',
    raw_event JSONB
);

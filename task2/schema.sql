CREATE TABLE call_records (
    id SERIAL PRIMARY KEY,
    customer_phone VARCHAR(15) NOT NULL,
    channel VARCHAR(10) NOT NULL,
    transcript TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    outcome VARCHAR(20) NOT NULL, -- resolved / escalated / failed
    confidence FLOAT CHECK (confidence BETWEEN 0 AND 1),
    csat INT CHECK (csat BETWEEN 1 AND 5),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    duration INT
);

-- Index 1: Fast lookup by customer phone
CREATE INDEX idx_customer_phone ON call_records(customer_phone);

-- Index 2: Quickly fetch recent calls
CREATE INDEX idx_timestamp ON call_records(timestamp DESC);

-- Index 3: Filter by outcome (analytics)
CREATE INDEX idx_outcome ON call_records(outcome);
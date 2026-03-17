import asyncpg

class CallRecordRepository:
    def __init__(self, dsn):
        self.dsn = dsn
        self.conn = None

    async def connect(self):
        self.conn = await asyncpg.connect(self.dsn)

    async def save(self, call_data: dict):
        query = """
        INSERT INTO call_records (
            customer_phone, channel, transcript,
            ai_response, outcome, confidence, csat, duration
        )
        VALUES ($1,$2,$3,$4,$5,$6,$7,$8)
        """

        await self.conn.execute(
            query,
            call_data["customer_phone"],
            call_data["channel"],
            call_data["transcript"],
            call_data["ai_response"],
            call_data["outcome"],
            call_data["confidence"],
            call_data.get("csat"),
            call_data["duration"]
        )

    async def get_recent(self, phone: str, limit: int = 5):
        query = """
        SELECT * FROM call_records
        WHERE customer_phone = $1
        ORDER BY timestamp DESC
        LIMIT $2
        """

        rows = await self.conn.fetch(query, phone, limit)
        return [dict(row) for row in rows]


# ✅ OUTSIDE CLASS (IMPORTANT)
async def get_low_resolution_intents(conn):
    query = """
    SELECT transcript AS intent,
           COUNT(*) FILTER (WHERE outcome = 'resolved') * 1.0 / COUNT(*) AS resolution_rate,
           AVG(csat) AS avg_csat
    FROM call_records
    WHERE timestamp >= NOW() - INTERVAL '7 days'
    GROUP BY transcript
    ORDER BY resolution_rate ASC
    LIMIT 5;
    """

    rows = await conn.fetch(query)
    return [dict(row) for row in rows]
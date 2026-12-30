from dataclasses import dataclass
from datetime import datetime
from typing import Iterable
from pydantic import BaseModel, ConfigDict, Field

class IncomingLogRecord(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    timestamp: datetime
    status: int = Field(ge=100, le=599)
    latency_ms: float = Field(ge=0)
    service: str = Field(min_length=1)

@dataclass(frozen=True)
class LogRecord:
    timestamp: datetime
    status: int
    latency_ms: float
    service: str

    @classmethod
    def from_incoming(cls, incoming: IncomingLogRecord) -> "LogRecord":
        return cls(
            timestamp=incoming.timestamp,
            status=incoming.status,
            latency_ms=incoming.latency_ms,
            service=incoming.service,
        )

@dataclass(frozen=True)
class AggregationSummary:
    total_count: int
    error_count: int
    avg_latency_ms: float

def aggregate_logs(records: Iterable[LogRecord]) -> AggregationSummary:
    items = list(records)
    if not items:
        return AggregationSummary(total_count=0, error_count=0, avg_latency_ms=0.0)

    total = len(items)
    errors = sum(1 for r in items if r.status >= 400)
    avg_latency = sum(r.latency_ms for r in items) / total
    return AggregationSummary(
        total_count=total,
        error_count=errors,
        avg_latency_ms=avg_latency
    )

# --- Example usage ---
raw_events = [
    {
        "timestamp": "2026-12-30T12:00:00Z",
        "status": 200,
        "latency_ms": 42.5,
        "service": "auth",
    },
    {
        "timestamp": "2026-12-30T12:01:00Z",
        "status": 503,
        "latency_ms": 180.0,
        "service": "payments",
    },
    {
        "timestamp": "not-a-date",
        "status": 999,
        "latency_ms": -5,
        "service": "",
    },
]

valid_records: list[LogRecord] = []
invalid_count = 0

for raw in raw_events:
    try:
        parsed = IncomingLogRecord.model_validate(raw)
        valid_records.append(LogRecord.from_incoming(parsed))
    except Exception:
        invalid_count += 1

summary = aggregate_logs(valid_records)
print(summary, f"invalid={invalid_count}")
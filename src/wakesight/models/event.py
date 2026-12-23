from dataclasses import dataclass
from datetime import datetime
from typing import Any

@dataclass
class Event:
    """Normalied representation of an AI coding agent event."""
    id: str
    session_id: str
    seq: int

    agent: str
    timestamp: datetime
    kind: str

    tool_name: str | None = None
    tool_input: dict[str, Any] | None = None
    tool_output: Any | None = None

    cwd: str | None = None
    project_root: str | None = None

    agent_version: str | None = None
    model: str | None = None

    input_tokens: int | None = None
    output_tokens: int | None = None
    cache_read_tokens: int | None = None
    cache_write_tokens: int | None = None
    reasoning_tokens: int | None = None

    parent_id: str | None = None
    is_sidechain: bool = False

    raw_ref: str | None = None


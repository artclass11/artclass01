from mcp.server.fastmcp import FastMCP

from app.main import AccessBrief

mcp = FastMCP("Gatherwell")


@mcp.tool()
def access_brief_checklist() -> dict[str, list[str] | str]:
    """Return practical details an event host can share before guests arrive."""
    return {
        "items": [
            "How to arrive and enter",
            "Step-free route and any limits",
            "Seating and accessible toilet details",
            "Sound, lighting, crowd, and quiet-space notes",
            "A way to ask the host a question",
        ],
        "note": "Share observed details; do not imply certification or guarantee access.",
    }


@mcp.tool()
def validate_access_brief(
    event_name: str,
    event_date: str = "",
    venue: str = "",
    address: str = "",
    start_time: str = "",
    arrival: str = "",
    step_free: str = "unknown",
    seating: str = "",
    toilets: str = "",
    sensory: str = "",
    other_access: str = "",
    contact: str = "",
) -> dict[str, object]:
    """Check a host-authored access brief without saving or publishing it."""
    brief = AccessBrief.model_validate(
        {
            "event_name": event_name,
            "event_date": event_date,
            "venue": venue,
            "address": address,
            "start_time": start_time,
            "arrival": arrival,
            "step_free": step_free,
            "seating": seating,
            "toilets": toilets,
            "sensory": sensory,
            "other_access": other_access,
            "contact": contact,
        }
    )
    missing = [
        key
        for key in ("event_date", "venue", "arrival")
        if not getattr(brief, key)
    ]
    return {
        "brief": brief.model_dump(),
        "readiness": "needs-details" if missing else "ready-to-review",
        "missing_details": missing,
        "stored": False,
    }


if __name__ == "__main__":
    mcp.run()

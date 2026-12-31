"""Builds the link that is encoded in each box's QR code."""

import json
import os
import socket
from pathlib import Path
from urllib.request import Request, urlopen

OPTIONS_PATH = Path("/data/options.json")
DEFAULT_LINK_BASE = "homeassistant://navigate"


def get_link_base() -> str:
    """Return the configured link base, without a trailing slash."""
    try:
        base = json.loads(OPTIONS_PATH.read_text()).get("qr_link_base")
    except (OSError, ValueError, AttributeError):
        base = None

    return (base or DEFAULT_LINK_BASE).strip().rstrip("/")


def get_app_slug() -> str:
    """Get the actual app identifier from Home Assistant Supervisor."""

    token = os.environ.get("SUPERVISOR_TOKEN")

    if not token:
        raise RuntimeError("SUPERVISOR_TOKEN is not available")

    request = Request(
        "http://supervisor/addons/self/info",
        headers={"Authorization": f"Bearer {token}"}
    )

    with urlopen(request, timeout=5) as response:
        result = json.load(response)

    slug = result.get("data", {}).get("slug")

    if not slug:
        raise RuntimeError("Supervisor did not return an app slug")

    return slug


def build_box_link(box_slug: str) -> str:
    return f"{get_link_base()}/{get_app_slug()}/box/{box_slug}"

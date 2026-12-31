"""Builds the link that is encoded in each box's QR code."""
import json
import os
import socket
from pathlib import Path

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
    """Return this app's Home Assistant slug, e.g. local_whereisit.

    Supervisor sets the container hostname to the slug, with "_" as "-".
    """
    return (os.environ.get("HOSTNAME") or socket.gethostname()).replace("-", "_")


def build_box_link(box_slug: str) -> str:
    return f"{get_link_base()}/{get_app_slug()}/box/{box_slug}"

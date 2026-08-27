"""
Module registry. Import and list every active module here — the
runner iterates over ALL_MODULES.

ALL_MODULES = native modules (gravatar, etc.) + every holehe-backed
service checker (Instagram, Twitter/X, Spotify, GitHub, Amazon, ...),
loaded dynamically so you don't have to hand-list 120 services here.
"""

from .gravatar import GravatarModule
from .holehe_bridge import build_holehe_modules, HOLEHE_AVAILABLE

NATIVE_MODULES = [
    GravatarModule(),
    # Add new native modules here, e.g. MyServiceModule(),
]

HOLEHE_MODULES = build_holehe_modules() if HOLEHE_AVAILABLE else []

ALL_MODULES = NATIVE_MODULES + HOLEHE_MODULES

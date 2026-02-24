"""Meta-operators skeletons (ARCH-LEVELS L10–L15).

Echo-Lite intentionally focuses on a minimal public-safe core (L0–L5) and a
simple controller (L6–L7). This package exists as a placeholder for future extensions.

All functions should:
- be deterministic
- return a float in [0, 1]
- avoid external deps
"""

from __future__ import annotations

__all__ = ["intent", "ethics", "longhorizon", "coupling", "metamodel", "differentiation"]

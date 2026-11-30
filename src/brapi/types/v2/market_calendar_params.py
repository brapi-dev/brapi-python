# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["MarketCalendarParams"]


class MarketCalendarParams(TypedDict, total=False):
    year: Optional[int]
    """Ano do calendário, de 2000 até dois anos à frente. Padrão: ano atual."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["MarketCalendarResponse", "Result"]


class Result(BaseModel):
    date: str
    """Data no formato YYYY-MM-DD."""

    name: str

    session_start: Optional[str] = FieldInfo(alias="sessionStart", default=None)
    """Início da negociação no horário de Brasília em `partial_session`.

    Nulo nos outros tipos.
    """

    type: Literal["national_holiday", "exchange_holiday", "partial_session"]
    """`national_holiday`: feriado nacional.

    `exchange_holiday`: dia sem pregão definido pela bolsa. `partial_session`:
    pregão com horário reduzido.
    """


class MarketCalendarResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    results: List[Result]

    took: int
    """Tempo de processamento, em milissegundos."""

    year: int

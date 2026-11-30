# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["MarketStatusResponse"]


class MarketStatusResponse(BaseModel):
    date: str
    """Data atual no horário de Brasília (YYYY-MM-DD)."""

    is_open: bool = FieldInfo(alias="isOpen")
    """
    Indica se o mercado de ações aceita negócios agora, na negociação ou no call de
    fechamento.
    """

    is_trading_day: bool = FieldInfo(alias="isTradingDay")
    """Indica se hoje tem pregão."""

    next_close: str = FieldInfo(alias="nextClose")
    """
    Próximo fim do pregão, após o call de fechamento, em ISO 8601 com o fuso de
    Brasília.
    """

    next_open: str = FieldInfo(alias="nextOpen")
    """Próximo início da negociação em ISO 8601, com o fuso de Brasília."""

    phase: Literal["pre_opening", "trading", "closing_call", "closed"]
    """
    Fase atual: `pre_opening` (pré-abertura), `trading` (negociação), `closing_call`
    (call de fechamento) ou `closed` (fechado).
    """

    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    timezone: Literal["America/Sao_Paulo"]

    took: int
    """Tempo de processamento, em milissegundos."""

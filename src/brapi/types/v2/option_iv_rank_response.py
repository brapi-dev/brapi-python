# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["OptionIvRankResponse", "Result", "ResultHistory"]


class ResultHistory(BaseModel):
    date: str
    """Pregão, YYYY-MM-DD."""

    iv: float
    """IV de 30 dias no fechamento do pregão, anual, em decimal."""


class Result(BaseModel):
    date: Optional[str] = None
    """Último pregão com IV calculada, YYYY-MM-DD."""

    high: Optional[float] = None
    """Maior IV da janela."""

    iv: Optional[float] = None
    """IV de 30 dias no último pregão, anual, em decimal."""

    iv_percentile: Optional[float] = FieldInfo(alias="ivPercentile", default=None)
    """Parte dos outros pregões da janela com IV menor que a de `date`, de 0 a 1.

    `null` quando a janela é curta.
    """

    iv_rank: Optional[float] = FieldInfo(alias="ivRank", default=None)
    """(iv - low) / (high - low), de 0 a 1. `null` quando a janela é curta."""

    low: Optional[float] = None
    """Menor IV da janela."""

    reason: Optional[Literal["not_available", "no_data", "insufficient_history"]] = None
    """
    Por que `ivRank` vem `null`: `not_available` (dado ainda não publicado),
    `no_data` (sem IV para o ativo) ou `insufficient_history` (menos de 120 pregões
    na janela).
    """

    underlying: str
    """Ativo subjacente."""

    window_days: int = FieldInfo(alias="windowDays")
    """Pregões com IV calculada nas 52 semanas que terminam em `date`."""

    window_start: Optional[str] = FieldInfo(alias="windowStart", default=None)
    """Primeiro pregão da janela com IV calculada."""

    history: Optional[List[ResultHistory]] = None
    """IV diária da janela. Só com `history=true`."""


class OptionIvRankResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    results: List[Result]

    took: int
    """Tempo de processamento, em milissegundos."""

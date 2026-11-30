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
    """
    IV de 30 dias no fechamento do pregão, anualizada em 365 dias corridos, em
    decimal.
    """


class Result(BaseModel):
    date: Optional[str] = None
    """Último pregão com IV calculada, YYYY-MM-DD."""

    high: Optional[float] = None
    """Maior IV da janela, pela mediana de 3 pregões seguidos."""

    iv: Optional[float] = None
    """IV de 30 dias no último pregão, anualizada em 365 dias corridos, em decimal."""

    iv_percentile: Optional[float] = FieldInfo(alias="ivPercentile", default=None)
    """Parte dos outros pregões da janela com IV menor que a de `date`, de 0 a 1.

    `null` quando `reason` não é `null`.
    """

    iv_rank: Optional[float] = FieldInfo(alias="ivRank", default=None)
    """(iv - low) / (high - low), limitado de 0 a 1.

    `null` quando `reason` não é `null`.
    """

    low: Optional[float] = None
    """Menor IV da janela, pela mediana de 3 pregões seguidos."""

    reason: Optional[Literal["not_available", "no_data", "insufficient_history", "stale"]] = None
    """
    Por que `ivRank` vem `null`: `not_available` (dado ainda não publicado),
    `no_data` (sem IV para o ativo), `insufficient_history` (menos de 180 pregões na
    janela) ou `stale` (o último valor do ativo está mais de 7 dias atrás do último
    pregão calculado).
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

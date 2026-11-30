# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "StockTechnicalIndicatorsResponse",
    "Result",
    "ResultData",
    "ResultDataValue",
    "ResultDataValueMacd",
    "ResultMeta",
]


class ResultDataValueMacd(BaseModel):
    """MACD(12, 26, 9): linha MACD, linha de sinal e histograma."""

    histogram: Optional[float] = None

    macd: Optional[float] = None

    signal: Optional[float] = None


class ResultDataValue(BaseModel):
    close: float
    """Fechamento usado no cálculo. É o fechamento ajustado quando ele existe."""

    date: int
    """Data do ponto em Unix timestamp, em segundos."""

    ema: Optional[float] = None
    """Média móvel exponencial de `period` pontos."""

    macd: Optional[ResultDataValueMacd] = None
    """MACD(12, 26, 9): linha MACD, linha de sinal e histograma."""

    rsi: Optional[float] = None
    """IFR (RSI) de `period` pontos, com suavização de Wilder."""

    sma: Optional[float] = None
    """Média móvel simples de `period` pontos."""


class ResultData(BaseModel):
    indicators: List[Literal["sma", "ema", "rsi", "macd"]]

    period: int

    used_interval: Literal["1d", "1wk", "1mo"] = FieldInfo(alias="usedInterval")

    used_range: str = FieldInfo(alias="usedRange")

    values: List[ResultDataValue]


class ResultMeta(BaseModel):
    required_warmup_bars: int = FieldInfo(alias="requiredWarmupBars")
    """Pontos necessários para o primeiro valor de todos os indicadores pedidos.

    Quando `warmupBars` é menor, as primeiras linhas trazem `null`.
    """

    warmup_bars: int = FieldInfo(alias="warmupBars")
    """Pontos anteriores à janela usados para aquecer o cálculo.

    Eles não entram em `values`.
    """


class Result(BaseModel):
    changed: bool

    data: ResultData

    meta: ResultMeta

    requested_symbol: str = FieldInfo(alias="requestedSymbol")

    symbol: str


class StockTechnicalIndicatorsResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    results: List[Result]

    took: int
    """Tempo de processamento, em milissegundos."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["StockTechnicalIndicatorsParams"]


class StockTechnicalIndicatorsParams(TypedDict, total=False):
    symbols: Required[str]
    """Tickers separados por vírgula.

    Ex.: PETR4,VALE3. O número máximo de tickers por chamada depende do plano.
    """

    indicators: str
    """Indicadores separados por vírgula: `sma`, `ema`, `rsi` e `macd`. Padrão: todos."""

    interval: Literal["1d", "1wk", "1mo"]
    """Intervalo entre os pontos. Padrão: 1d."""

    period: int
    """Número de pontos de `sma`, `ema` e `rsi`.

    O `macd` usa sempre 12, 26 e 9. Padrão: 14.
    """

    range: Literal["1d", "2d", "5d", "7d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "10y", "ytd", "max"]
    """Janela das linhas retornadas.

    O plano define os valores aceitos, como no histórico de preços. Padrão: 3mo.
    """

    sort_order: Annotated[Literal["asc", "desc"], PropertyInfo(alias="sortOrder")]
    """Ordem das linhas por data."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["IndicatorHistoryResponse", "History"]


class History(BaseModel):
    dividend_yield12m: Optional[float] = FieldInfo(alias="dividendYield12m", default=None)
    """Rendimentos pagos nos últimos 12 meses, sem amortizações, divididos por `price`.

    É uma fração: `0.13` é 13%. Em um fundo que devolve o capital aos cotistas, o
    preço cai a cada amortização e o valor pode passar de `1`.
    """

    dividend_yield1m: Optional[float] = FieldInfo(alias="dividendYield1m", default=None)
    """Rendimentos pagos no último mês, sem amortizações, divididos por `price`.

    É uma fração: `0.01` é 1%.
    """

    equity: Optional[float] = None

    monthly_return: Optional[float] = FieldInfo(alias="monthlyReturn", default=None)

    nav_per_share: Optional[float] = FieldInfo(alias="navPerShare", default=None)

    price: Optional[float] = None

    price_to_nav: Optional[float] = FieldInfo(alias="priceToNav", default=None)

    reference_date: str = FieldInfo(alias="referenceDate")

    segment_type: Optional[str] = FieldInfo(alias="segmentType", default=None)

    shares_outstanding: Optional[float] = FieldInfo(alias="sharesOutstanding", default=None)

    symbol: str

    total_assets: Optional[float] = FieldInfo(alias="totalAssets", default=None)

    total_investors: Optional[float] = FieldInfo(alias="totalInvestors", default=None)


class IndicatorHistoryResponse(BaseModel):
    history: List[History]

    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    took: int
    """Tempo de processamento, em milissegundos."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["TickerResolveResponse", "Result"]


class Result(BaseModel):
    changed: bool
    """`true` quando o ticker enviado foi trocado pelo ticker atual."""

    effective_date: Optional[str] = FieldInfo(alias="effectiveDate", default=None)
    """Data de início da negociação do novo ticker.

    Na incorporação de um fundo, é a data de entrega das cotas novas. Nulo quando
    não há mudança.
    """

    requested_symbol: str = FieldInfo(alias="requestedSymbol")
    """Ticker enviado na requisição."""

    status: Literal["active", "renamed", "unknown"]
    """`renamed` quando o ticker enviado mudou.

    `active` quando não há renome conhecido e o ticker está na lista da brapi.
    `unknown` quando o ticker não foi encontrado.
    """

    symbol: str
    """Ticker atual. Use este nas próximas consultas."""

    conversion_ratio: Optional[float] = FieldInfo(alias="conversionRatio", default=None)
    """Quantidade de ações ou cotas novas para cada antiga.

    É 1 quando só o código mudou. Ausente quando a proporção não foi confirmada.
    """

    last_trade_date: Optional[str] = FieldInfo(alias="lastTradeDate", default=None)
    """Último dia com negociação, no formato YYYY-MM-DD.

    Presente só quando `status` é `unknown`. Nulo quando não há histórico de preços.
    """

    reason: Optional[Literal["delisted", "no_recent_trades", "not_found"]] = None
    """Motivo do `unknown`.

    `delisted` quando o ticker já teve negociação e saiu da bolsa.
    `no_recent_trades` quando continua listado, mas sem negociação recente.
    `not_found` quando não está no mercado à vista nem no histórico de preços.
    Presente só quando `status` é `unknown`. Nulo quando não foi possível verificar.
    """


class TickerResolveResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    results: List[Result]

    took: int
    """Tempo de processamento, em milissegundos."""

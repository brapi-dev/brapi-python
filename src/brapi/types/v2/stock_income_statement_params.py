# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["StockIncomeStatementParams"]


class StockIncomeStatementParams(TypedDict, total=False):
    symbols: Required[str]
    """Tickers separados por vírgula.

    Ex.: PETR4,VALE3. `requestedSymbol` identifica o ticker enviado e `symbol`
    identifica os dados retornados.
    """

    consolidation_type: Annotated[Literal["consolidated", "individual"], PropertyInfo(alias="consolidationType")]
    """Traz só os períodos desta base.

    Sem ele, cada período usa o consolidado quando ele existe. Use `individual` para
    comparar anos na mesma base: toda empresa da CVM entrega o individual.
    """

    end_date: Annotated[str, PropertyInfo(alias="endDate")]
    """Data final no formato YYYY-MM-DD. Filtra pela data de encerramento do período."""

    period: Literal["annual", "quarterly"]
    """Período de cada linha: anual ou trimestral."""

    start_date: Annotated[str, PropertyInfo(alias="startDate")]
    """Data inicial no formato YYYY-MM-DD.

    Filtra pela data de encerramento do período.
    """

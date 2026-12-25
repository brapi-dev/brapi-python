# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["StockDerivativesParams"]


class StockDerivativesParams(TypedDict, total=False):
    symbols: Required[str]
    """Tickers separados por vírgula. Máximo de 20."""

    end_year: Annotated[int, PropertyInfo(alias="endYear")]
    """Último exercício social. Padrão: o mais recente disponível."""

    start_year: Annotated[int, PropertyInfo(alias="startYear")]
    """Primeiro exercício social. Padrão: o mais antigo disponível."""

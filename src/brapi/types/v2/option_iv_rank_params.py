# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["OptionIvRankParams"]


class OptionIvRankParams(TypedDict, total=False):
    underlying: Required[str]
    """Um ou mais tickers do ativo subjacente, separados por vírgula. Máximo: 20."""

    history: Literal["true", "false"]
    """`true` inclui a IV diária da janela em `history`. Padrão: `false`."""

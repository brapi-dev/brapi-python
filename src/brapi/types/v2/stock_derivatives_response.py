# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["StockDerivativesResponse", "Result", "ResultData", "ResultDataStatement", "ResultDataStatementDerivative"]


class ResultDataStatementDerivative(BaseModel):
    fair_value: Optional[float] = FieldInfo(alias="fairValue", default=None)
    """Valor justo em R$ no fim do exercício.

    Positivo: a empresa tem a receber. Negativo: tem a pagar.
    """

    fair_value_asset: Optional[float] = FieldInfo(alias="fairValueAsset", default=None)
    """Parte ativa do valor justo, em R$, quando informada."""

    fair_value_liability: Optional[float] = FieldInfo(alias="fairValueLiability", default=None)
    """Parte passiva do valor justo, em R$, quando informada. Sempre positiva."""

    hedge: Literal["cash_flow", "fair_value", "net_investment", "none", "not_stated"]
    """
    Designação contábil: `cash_flow` (fluxo de caixa), `fair_value` (valor justo),
    `net_investment` (investimento no exterior), `none` (a empresa diz que não
    designa) ou `not_stated` (o relatório não informa).
    """

    instrument: Literal["swap", "forward", "option", "future", "embedded", "other"]
    """
    `swap`, `forward` (termo e NDF), `option`, `future`, `embedded` (derivativo
    embutido) ou `other`.
    """

    name: str
    """Contrato ou grupo de contratos, como na nota explicativa."""

    notional: Optional[float] = None
    """Valor nocional, na unidade de `notionalUnit`.

    Null quando o relatório não informa.
    """

    notional_unit: Optional[str] = FieldInfo(alias="notionalUnit", default=None)
    """
    Moeda (BRL, USD, EUR...) ou quantidade (`t`, `bbl`, `MWh`, `arroba`, `sc`, `bu`,
    `lb`, `oz`, `m3`, `contract`...).
    """

    page: Optional[int] = None
    """Página do relatório em PDF."""

    pay_notional: Optional[float] = FieldInfo(alias="payNotional", default=None)
    """
    Nocional da ponta passiva de um swap, quando é diferente do nocional da ponta
    ativa.
    """

    pay_notional_unit: Optional[str] = FieldInfo(alias="payNotionalUnit", default=None)

    position: Optional[Literal["long", "short"]] = None
    """Posição comprada (`long`) ou vendida (`short`), quando informada."""

    risk: Literal["currency", "interest", "inflation", "commodity", "equity", "credit", "mixed", "other"]
    """
    Risco que o contrato cobre: `currency` (câmbio), `interest` (juros),
    `inflation`, `commodity`, `equity` (ações), `credit`, `mixed` (mais de um) ou
    `other`.
    """

    table: Optional[str] = None
    """Tabela ou nota de onde vem a linha."""

    underlying: Optional[str] = None
    """Moeda, índice ou mercadoria do contrato."""


class ResultDataStatement(BaseModel):
    derivatives: List[ResultDataStatementDerivative]

    filed_at: Optional[str] = FieldInfo(alias="filedAt", default=None)
    """Data de entrega do relatório."""

    fiscal_year: int = FieldInfo(alias="fiscalYear")

    period_end: str = FieldInfo(alias="periodEnd")
    """Data das posições: o fim do exercício social."""

    source_url: Optional[str] = FieldInfo(alias="sourceUrl", default=None)
    """Relatório completo, no site da CVM."""

    status: Literal["reported", "none", "under_review"]
    """
    `reported`: os contratos estão em `derivatives` e a soma confere com o total do
    relatório. `none`: a empresa não tinha derivativos em aberto. `under_review`: os
    valores ainda não passaram na conferência e não aparecem.
    """

    total_fair_value: Optional[float] = FieldInfo(alias="totalFairValue", default=None)
    """Soma do valor justo dos contratos, em R$."""


class ResultData(BaseModel):
    cnpj: str

    company_name: str = FieldInfo(alias="companyName")

    statements: List[ResultDataStatement]
    """Um item por exercício, do mais recente ao mais antigo."""


class Result(BaseModel):
    changed: bool

    data: ResultData

    requested_symbol: str = FieldInfo(alias="requestedSymbol")

    symbol: str


class StockDerivativesResponse(BaseModel):
    requested_at: datetime = FieldInfo(alias="requestedAt")
    """Data e hora da requisição em ISO 8601."""

    results: List[Result]

    took: int
    """Tempo de processamento, em milissegundos."""

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["FinancialDataEntry"]


class FinancialDataEntry(BaseModel):
    """Dados financeiros dos últimos 12 meses."""

    current_price: Optional[float] = FieldInfo(alias="currentPrice", default=None)
    """Preço atual"""

    current_ratio: Optional[float] = FieldInfo(alias="currentRatio", default=None)
    """Liquidez corrente"""

    debt_to_equity: Optional[float] = FieldInfo(alias="debtToEquity", default=None)
    """Dívida/PL"""

    earnings_growth: Optional[float] = FieldInfo(alias="earningsGrowth", default=None)
    """
    Crescimento do lucro atribuível aos controladores nos últimos 4 trimestres,
    contra os 4 trimestres anteriores. Para a variação anual, use
    `earningsGrowthAnnual`.
    """

    earnings_growth_annual: Optional[float] = FieldInfo(alias="earningsGrowthAnnual", default=None)
    """
    Crescimento do lucro atribuível aos controladores no último exercício completo,
    contra o exercício anterior.
    """

    ebitda: Optional[float] = None
    """EBITDA"""

    ebitda_margins: Optional[float] = FieldInfo(alias="ebitdaMargins", default=None)
    """Margem EBITDA"""

    financial_currency: Optional[str] = FieldInfo(alias="financialCurrency", default=None)
    """Moeda"""

    free_cashflow: Optional[float] = FieldInfo(alias="freeCashflow", default=None)
    """Fluxo de caixa livre"""

    gross_margins: Optional[float] = FieldInfo(alias="grossMargins", default=None)
    """Margem bruta"""

    gross_profits: Optional[float] = FieldInfo(alias="grossProfits", default=None)
    """Lucro bruto"""

    operating_cashflow: Optional[float] = FieldInfo(alias="operatingCashflow", default=None)
    """Fluxo de caixa operacional"""

    operating_margins: Optional[float] = FieldInfo(alias="operatingMargins", default=None)
    """Margem operacional"""

    profit_margins: Optional[float] = FieldInfo(alias="profitMargins", default=None)
    """Margem de lucro"""

    quick_ratio: Optional[float] = FieldInfo(alias="quickRatio", default=None)
    """Liquidez seca"""

    return_on_assets: Optional[float] = FieldInfo(alias="returnOnAssets", default=None)
    """ROA"""

    return_on_equity: Optional[float] = FieldInfo(alias="returnOnEquity", default=None)
    """ROE"""

    revenue_growth: Optional[float] = FieldInfo(alias="revenueGrowth", default=None)
    """
    Crescimento da receita nos últimos 4 trimestres, contra os 4 trimestres
    anteriores. Para a variação anual, use `revenueGrowthAnnual`.
    """

    revenue_growth_annual: Optional[float] = FieldInfo(alias="revenueGrowthAnnual", default=None)
    """
    Crescimento da receita líquida no último exercício completo, contra o exercício
    anterior.
    """

    revenue_per_share: Optional[float] = FieldInfo(alias="revenuePerShare", default=None)
    """Receita por ação"""

    symbol: str
    """Ticker do ativo"""

    total_cash: Optional[float] = FieldInfo(alias="totalCash", default=None)
    """Caixa total"""

    total_cash_per_share: Optional[float] = FieldInfo(alias="totalCashPerShare", default=None)
    """Caixa por ação"""

    total_debt: Optional[float] = FieldInfo(alias="totalDebt", default=None)
    """Dívida bruta: loansAndFinancing + longTermLoansAndFinancing do balanço.

    Inclui as debêntures e os arrendamentos que a empresa informa nesse grupo.
    """

    total_revenue: Optional[float] = FieldInfo(alias="totalRevenue", default=None)
    """Receita total"""

    type: Optional[str] = None
    """Tipo (ttm, yearly, quarterly)"""

    updated_at: Optional[str] = FieldInfo(alias="updatedAt", default=None)
    """Data de atualização"""

    basel_ratio: Optional[float] = FieldInfo(alias="baselRatio", default=None)
    """Índice de Basileia do conglomerado prudencial do banco, em fração (0.15 = 15%).

    Só em `/api/v2/stocks/financial-data` com `mode=current`. `null` para empresas
    que não são bancos.
    """

    capital_ratios_date: Optional[str] = FieldInfo(alias="capitalRatiosDate", default=None)
    """Fim do trimestre dos índices de capital, em AAAA-MM-DD.

    Pode ser anterior a `endDate`. `null` para empresas que não são bancos.
    """

    common_equity_tier1_ratio: Optional[float] = FieldInfo(alias="commonEquityTier1Ratio", default=None)
    """Índice de Capital Principal do banco, em fração.

    `null` para empresas que não são bancos.
    """

    end_date: Optional[str] = FieldInfo(alias="endDate", default=None)
    """Fim do último trimestre incluído nos valores de 12 meses, em AAAA-MM-DD.

    É também a data do balanço usado. Nas séries históricas, é a data de cada
    período.
    """

    net_debt_to_ebitda: Optional[float] = FieldInfo(alias="netDebtToEbitda", default=None)
    """
    Dívida líquida/EBITDA: dívida bruta − caixa e aplicações de curto prazo,
    dividida pelo EBITDA dos últimos 4 trimestres. Negativo quando o caixa supera a
    dívida. `null` para bancos e seguradoras, sem algum dado, com EBITDA zero ou
    negativo, ou, nos valores atuais, quando o último balanço tem mais de 16 meses.
    """

    net_debt_to_equity: Optional[float] = FieldInfo(alias="netDebtToEquity", default=None)
    """
    Dívida líquida/PL: dívida bruta − caixa e aplicações de curto prazo, dividida
    pelo patrimônio líquido do mesmo balanço. Negativo quando o caixa supera a
    dívida. `null` para bancos e seguradoras, sem algum dado, com patrimônio líquido
    zero ou negativo, ou, nos valores atuais, quando o último balanço tem mais de 16
    meses.
    """

    return_on_invested_capital: Optional[float] = FieldInfo(alias="returnOnInvestedCapital", default=None)
    """
    ROIC: EBIT dos últimos 4 trimestres × (1 − 34%), dividido por patrimônio
    líquido + dívida bruta − caixa e aplicações de curto prazo. `null` para bancos e
    seguradoras, sem algum dado, com capital investido zero ou negativo, ou, nos
    valores atuais, quando o último balanço tem mais de 16 meses.
    """

    tier1_ratio: Optional[float] = FieldInfo(alias="tier1Ratio", default=None)
    """Índice de Capital Nível I do banco, em fração.

    `null` para empresas que não são bancos.
    """

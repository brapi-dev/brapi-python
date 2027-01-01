# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from brapi import Brapi, AsyncBrapi
from tests.utils import assert_matches_type
from brapi._utils import parse_datetime
from brapi.types.v2 import (
    StockQuoteResponse,
    StockSharesResponse,
    StockProfileResponse,
    StockCashFlowResponse,
    StockScreenerResponse,
    StockDividendsResponse,
    StockHistoricalResponse,
    StockStatisticsResponse,
    StockValueAddedResponse,
    StockDerivativesResponse,
    StockBalanceSheetResponse,
    StockShareholdersResponse,
    StockFinancialDataResponse,
    StockIncomeStatementResponse,
    StockEarningsCalendarResponse,
    StockOwnershipNetworkResponse,
    StockInsiderTransactionsResponse,
    StockTechnicalIndicatorsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestStocks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_balance_sheet(self, client: Brapi) -> None:
        stock = client.v2.stocks.balance_sheet(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    def test_method_balance_sheet_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.balance_sheet(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_balance_sheet(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.balance_sheet(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_balance_sheet(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.balance_sheet(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_cash_flow(self, client: Brapi) -> None:
        stock = client.v2.stocks.cash_flow(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    def test_method_cash_flow_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.cash_flow(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_cash_flow(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.cash_flow(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_cash_flow(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.cash_flow(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockCashFlowResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_derivatives(self, client: Brapi) -> None:
        stock = client.v2.stocks.derivatives(
            symbols="PETR4",
        )
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    def test_method_derivatives_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.derivatives(
            symbols="PETR4",
            end_year=2025,
            start_year=2025,
        )
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_derivatives(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.derivatives(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_derivatives(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.derivatives(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockDerivativesResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_dividends(self, client: Brapi) -> None:
        stock = client.v2.stocks.dividends(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    def test_method_dividends_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.dividends(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            include_raw="true",
            sort_by="paymentDate",
            sort_order="desc",
            start_date="2024-01-01",
        )
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_dividends(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.dividends(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_dividends(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.dividends(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockDividendsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_earnings_calendar(self, client: Brapi) -> None:
        stock = client.v2.stocks.earnings_calendar()
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    def test_method_earnings_calendar_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.earnings_calendar(
            cnpjs="33541368000116",
            date_status="confirmed",
            from_="2026-11-01",
            limit=50,
            page=1,
            status="scheduled",
            symbols="TIMS3",
            to="2026-11-15",
            types="quarterly",
            updated_since=parse_datetime("2026-10-31T00:00:00Z"),
        )
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_earnings_calendar(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.earnings_calendar()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_earnings_calendar(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.earnings_calendar() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_financial_data(self, client: Brapi) -> None:
        stock = client.v2.stocks.financial_data(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    def test_method_financial_data_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.financial_data(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            mode="current",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_financial_data(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.financial_data(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_financial_data(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.financial_data(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_historical(self, client: Brapi) -> None:
        stock = client.v2.stocks.historical(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    def test_method_historical_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.historical(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            include_raw="true",
            interval="1d",
            range="1y",
            sort_order="desc",
            start_date="2024-01-01",
        )
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_historical(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.historical(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_historical(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.historical(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockHistoricalResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_income_statement(self, client: Brapi) -> None:
        stock = client.v2.stocks.income_statement(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    def test_method_income_statement_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.income_statement(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_income_statement(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.income_statement(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_income_statement(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.income_statement(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_insider_transactions(self, client: Brapi) -> None:
        stock = client.v2.stocks.insider_transactions(
            symbols="VALE3",
        )
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    def test_method_insider_transactions_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.insider_transactions(
            symbols="VALE3",
            all_versions="true",
            company_relation="company",
            direction="credit",
            end_date="2026-08-31",
            limit=1,
            movement_type="Compra à vista",
            page=1,
            role_group="controller",
            start_date="2026-08-01",
        )
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_insider_transactions(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.insider_transactions(
            symbols="VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_insider_transactions(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.insider_transactions(
            symbols="VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_ownership_network(self, client: Brapi) -> None:
        stock = client.v2.stocks.ownership_network()
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    def test_method_ownership_network_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.ownership_network(
            depth=1,
            include_persons="true",
            limit=1,
            listed_only="true",
            min_percent=0,
            symbol="ITUB4",
        )
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_ownership_network(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.ownership_network()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_ownership_network(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.ownership_network() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_profile(self, client: Brapi) -> None:
        stock = client.v2.stocks.profile(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockProfileResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_profile(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.profile(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockProfileResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_profile(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.profile(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockProfileResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_quote(self, client: Brapi) -> None:
        stock = client.v2.stocks.quote(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockQuoteResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_quote(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.quote(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockQuoteResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_quote(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.quote(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockQuoteResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_screener(self, client: Brapi) -> None:
        stock = client.v2.stocks.screener()
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    def test_method_screener_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.screener(
            book_value_per_share_max=0,
            book_value_per_share_min=0,
            change_percent_max=0,
            change_percent_min=0,
            current_ratio_max=0,
            current_ratio_min=0,
            debt_to_equity_max=0,
            debt_to_equity_min=0,
            dividend_yield_max=0,
            dividend_yield_min=0,
            earnings_growth_annual_max=0,
            earnings_growth_annual_min=0,
            earnings_growth_max=0,
            earnings_growth_min=0,
            earnings_per_share_max=0,
            earnings_per_share_min=0,
            ebitda_margin_max=0,
            ebitda_margin_min=0,
            ebitda_max=0,
            ebitda_min=0,
            enterprise_to_ebitda_max=0,
            enterprise_to_ebitda_min=0,
            enterprise_to_revenue_max=0,
            enterprise_to_revenue_min=0,
            enterprise_value_max=0,
            enterprise_value_min=0,
            fifty_two_week_change_max=0,
            fifty_two_week_change_min=0,
            free_cashflow_max=0,
            free_cashflow_min=0,
            gross_margin_max=0,
            gross_margin_min=0,
            last_price_max=0,
            last_price_min=0,
            limit=20,
            market_cap_max=0,
            market_cap_min=0,
            net_debt_to_ebitda_max=0,
            net_debt_to_ebitda_min=0,
            net_margin_max=0,
            net_margin_min=0,
            operating_margin_max=0,
            operating_margin_min=0,
            page=1,
            peg_ratio_max=0,
            peg_ratio_min=0,
            price_to_book_max=0,
            price_to_book_min=0,
            quick_ratio_max=0,
            quick_ratio_min=0,
            return_on_assets_max=0,
            return_on_assets_min=0,
            return_on_equity_max=0,
            return_on_equity_min=0,
            revenue_growth_annual_max=0,
            revenue_growth_annual_min=0,
            revenue_growth_max=0,
            revenue_growth_min=0,
            search="BANCO",
            sector="Finance",
            sort_by="dividendYield",
            sort_order="desc",
            subsector="Energia Elétrica",
            sub_type="unit",
            total_cash_max=0,
            total_cash_min=0,
            total_debt_max=0,
            total_debt_min=0,
            total_revenue_max=0,
            total_revenue_min=0,
            trailing_pe_max=0,
            trailing_pe_min=0,
            type="stock",
            volume_max=0,
            volume_min=0,
        )
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_screener(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.screener()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_screener(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.screener() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockScreenerResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_shareholders(self, client: Brapi) -> None:
        stock = client.v2.stocks.shareholders(
            symbols="PETR4",
        )
        assert_matches_type(StockShareholdersResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_shareholders(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.shareholders(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockShareholdersResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_shareholders(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.shareholders(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockShareholdersResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_shares(self, client: Brapi) -> None:
        stock = client.v2.stocks.shares(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    def test_method_shares_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.shares(
            symbols="PETR4,VALE3",
            end_date="2026-12-31",
            mode="current",
            start_date="2020-01-01",
        )
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_shares(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.shares(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_shares(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.shares(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockSharesResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_statistics(self, client: Brapi) -> None:
        stock = client.v2.stocks.statistics(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    def test_method_statistics_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.statistics(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            mode="current",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_statistics(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.statistics(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_statistics(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.statistics(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockStatisticsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_technical_indicators(self, client: Brapi) -> None:
        stock = client.v2.stocks.technical_indicators(
            symbols="PETR4",
        )
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    def test_method_technical_indicators_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.technical_indicators(
            symbols="PETR4",
            indicators="rsi,sma,ema,macd",
            interval="1d",
            period=14,
            range="3mo",
            sort_order="desc",
        )
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_technical_indicators(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.technical_indicators(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_technical_indicators(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.technical_indicators(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_value_added(self, client: Brapi) -> None:
        stock = client.v2.stocks.value_added(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    def test_method_value_added_with_all_params(self, client: Brapi) -> None:
        stock = client.v2.stocks.value_added(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    def test_raw_response_value_added(self, client: Brapi) -> None:
        response = client.v2.stocks.with_raw_response.value_added(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = response.parse()
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    def test_streaming_response_value_added(self, client: Brapi) -> None:
        with client.v2.stocks.with_streaming_response.value_added(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = response.parse()
            assert_matches_type(StockValueAddedResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncStocks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_balance_sheet(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.balance_sheet(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    async def test_method_balance_sheet_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.balance_sheet(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_balance_sheet(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.balance_sheet(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_balance_sheet(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.balance_sheet(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockBalanceSheetResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_cash_flow(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.cash_flow(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    async def test_method_cash_flow_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.cash_flow(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_cash_flow(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.cash_flow(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockCashFlowResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_cash_flow(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.cash_flow(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockCashFlowResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_derivatives(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.derivatives(
            symbols="PETR4",
        )
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    async def test_method_derivatives_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.derivatives(
            symbols="PETR4",
            end_year=2025,
            start_year=2025,
        )
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_derivatives(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.derivatives(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockDerivativesResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_derivatives(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.derivatives(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockDerivativesResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_dividends(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.dividends(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    async def test_method_dividends_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.dividends(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            include_raw="true",
            sort_by="paymentDate",
            sort_order="desc",
            start_date="2024-01-01",
        )
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_dividends(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.dividends(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockDividendsResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_dividends(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.dividends(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockDividendsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_earnings_calendar(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.earnings_calendar()
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    async def test_method_earnings_calendar_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.earnings_calendar(
            cnpjs="33541368000116",
            date_status="confirmed",
            from_="2026-11-01",
            limit=50,
            page=1,
            status="scheduled",
            symbols="TIMS3",
            to="2026-11-15",
            types="quarterly",
            updated_since=parse_datetime("2026-10-31T00:00:00Z"),
        )
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_earnings_calendar(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.earnings_calendar()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_earnings_calendar(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.earnings_calendar() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockEarningsCalendarResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_financial_data(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.financial_data(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    async def test_method_financial_data_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.financial_data(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            mode="current",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_financial_data(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.financial_data(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_financial_data(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.financial_data(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockFinancialDataResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_historical(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.historical(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    async def test_method_historical_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.historical(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            include_raw="true",
            interval="1d",
            range="1y",
            sort_order="desc",
            start_date="2024-01-01",
        )
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_historical(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.historical(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockHistoricalResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_historical(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.historical(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockHistoricalResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_income_statement(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.income_statement(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    async def test_method_income_statement_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.income_statement(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_income_statement(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.income_statement(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_income_statement(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.income_statement(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockIncomeStatementResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_insider_transactions(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.insider_transactions(
            symbols="VALE3",
        )
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    async def test_method_insider_transactions_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.insider_transactions(
            symbols="VALE3",
            all_versions="true",
            company_relation="company",
            direction="credit",
            end_date="2026-08-31",
            limit=1,
            movement_type="Compra à vista",
            page=1,
            role_group="controller",
            start_date="2026-08-01",
        )
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_insider_transactions(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.insider_transactions(
            symbols="VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_insider_transactions(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.insider_transactions(
            symbols="VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockInsiderTransactionsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_ownership_network(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.ownership_network()
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    async def test_method_ownership_network_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.ownership_network(
            depth=1,
            include_persons="true",
            limit=1,
            listed_only="true",
            min_percent=0,
            symbol="ITUB4",
        )
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_ownership_network(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.ownership_network()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_ownership_network(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.ownership_network() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockOwnershipNetworkResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_profile(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.profile(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockProfileResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_profile(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.profile(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockProfileResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_profile(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.profile(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockProfileResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_quote(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.quote(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockQuoteResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_quote(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.quote(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockQuoteResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_quote(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.quote(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockQuoteResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_screener(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.screener()
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    async def test_method_screener_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.screener(
            book_value_per_share_max=0,
            book_value_per_share_min=0,
            change_percent_max=0,
            change_percent_min=0,
            current_ratio_max=0,
            current_ratio_min=0,
            debt_to_equity_max=0,
            debt_to_equity_min=0,
            dividend_yield_max=0,
            dividend_yield_min=0,
            earnings_growth_annual_max=0,
            earnings_growth_annual_min=0,
            earnings_growth_max=0,
            earnings_growth_min=0,
            earnings_per_share_max=0,
            earnings_per_share_min=0,
            ebitda_margin_max=0,
            ebitda_margin_min=0,
            ebitda_max=0,
            ebitda_min=0,
            enterprise_to_ebitda_max=0,
            enterprise_to_ebitda_min=0,
            enterprise_to_revenue_max=0,
            enterprise_to_revenue_min=0,
            enterprise_value_max=0,
            enterprise_value_min=0,
            fifty_two_week_change_max=0,
            fifty_two_week_change_min=0,
            free_cashflow_max=0,
            free_cashflow_min=0,
            gross_margin_max=0,
            gross_margin_min=0,
            last_price_max=0,
            last_price_min=0,
            limit=20,
            market_cap_max=0,
            market_cap_min=0,
            net_debt_to_ebitda_max=0,
            net_debt_to_ebitda_min=0,
            net_margin_max=0,
            net_margin_min=0,
            operating_margin_max=0,
            operating_margin_min=0,
            page=1,
            peg_ratio_max=0,
            peg_ratio_min=0,
            price_to_book_max=0,
            price_to_book_min=0,
            quick_ratio_max=0,
            quick_ratio_min=0,
            return_on_assets_max=0,
            return_on_assets_min=0,
            return_on_equity_max=0,
            return_on_equity_min=0,
            revenue_growth_annual_max=0,
            revenue_growth_annual_min=0,
            revenue_growth_max=0,
            revenue_growth_min=0,
            search="BANCO",
            sector="Finance",
            sort_by="dividendYield",
            sort_order="desc",
            subsector="Energia Elétrica",
            sub_type="unit",
            total_cash_max=0,
            total_cash_min=0,
            total_debt_max=0,
            total_debt_min=0,
            total_revenue_max=0,
            total_revenue_min=0,
            trailing_pe_max=0,
            trailing_pe_min=0,
            type="stock",
            volume_max=0,
            volume_min=0,
        )
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_screener(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.screener()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockScreenerResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_screener(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.screener() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockScreenerResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_shareholders(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.shareholders(
            symbols="PETR4",
        )
        assert_matches_type(StockShareholdersResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_shareholders(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.shareholders(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockShareholdersResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_shareholders(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.shareholders(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockShareholdersResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_shares(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.shares(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    async def test_method_shares_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.shares(
            symbols="PETR4,VALE3",
            end_date="2026-12-31",
            mode="current",
            start_date="2020-01-01",
        )
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_shares(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.shares(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockSharesResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_shares(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.shares(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockSharesResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_statistics(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.statistics(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    async def test_method_statistics_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.statistics(
            symbols="PETR4,VALE3",
            end_date="2024-12-31",
            mode="current",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_statistics(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.statistics(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockStatisticsResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_statistics(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.statistics(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockStatisticsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_technical_indicators(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.technical_indicators(
            symbols="PETR4",
        )
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    async def test_method_technical_indicators_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.technical_indicators(
            symbols="PETR4",
            indicators="rsi,sma,ema,macd",
            interval="1d",
            period=14,
            range="3mo",
            sort_order="desc",
        )
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_technical_indicators(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.technical_indicators(
            symbols="PETR4",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_technical_indicators(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.technical_indicators(
            symbols="PETR4",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockTechnicalIndicatorsResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_value_added(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.value_added(
            symbols="PETR4,VALE3",
        )
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    async def test_method_value_added_with_all_params(self, async_client: AsyncBrapi) -> None:
        stock = await async_client.v2.stocks.value_added(
            symbols="PETR4,VALE3",
            consolidation_type="individual",
            end_date="2024-12-31",
            period="annual",
            start_date="2024-01-01",
        )
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    async def test_raw_response_value_added(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.stocks.with_raw_response.value_added(
            symbols="PETR4,VALE3",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stock = await response.parse()
        assert_matches_type(StockValueAddedResponse, stock, path=["response"])

    @parametrize
    async def test_streaming_response_value_added(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.stocks.with_streaming_response.value_added(
            symbols="PETR4,VALE3",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stock = await response.parse()
            assert_matches_type(StockValueAddedResponse, stock, path=["response"])

        assert cast(Any, response.is_closed) is True

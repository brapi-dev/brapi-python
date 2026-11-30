# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from brapi import Brapi, AsyncBrapi
from tests.utils import assert_matches_type
from brapi.types.v2 import MarketStatusResponse, MarketCalendarResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMarket:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_calendar(self, client: Brapi) -> None:
        market = client.v2.market.calendar()
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    def test_method_calendar_with_all_params(self, client: Brapi) -> None:
        market = client.v2.market.calendar(
            year=2026,
        )
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    def test_raw_response_calendar(self, client: Brapi) -> None:
        response = client.v2.market.with_raw_response.calendar()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        market = response.parse()
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    def test_streaming_response_calendar(self, client: Brapi) -> None:
        with client.v2.market.with_streaming_response.calendar() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            market = response.parse()
            assert_matches_type(MarketCalendarResponse, market, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_status(self, client: Brapi) -> None:
        market = client.v2.market.status()
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    def test_method_status_with_all_params(self, client: Brapi) -> None:
        market = client.v2.market.status(
            format="json",
        )
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    def test_raw_response_status(self, client: Brapi) -> None:
        response = client.v2.market.with_raw_response.status()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        market = response.parse()
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    def test_streaming_response_status(self, client: Brapi) -> None:
        with client.v2.market.with_streaming_response.status() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            market = response.parse()
            assert_matches_type(MarketStatusResponse, market, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMarket:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_calendar(self, async_client: AsyncBrapi) -> None:
        market = await async_client.v2.market.calendar()
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    async def test_method_calendar_with_all_params(self, async_client: AsyncBrapi) -> None:
        market = await async_client.v2.market.calendar(
            year=2026,
        )
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    async def test_raw_response_calendar(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.market.with_raw_response.calendar()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        market = await response.parse()
        assert_matches_type(MarketCalendarResponse, market, path=["response"])

    @parametrize
    async def test_streaming_response_calendar(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.market.with_streaming_response.calendar() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            market = await response.parse()
            assert_matches_type(MarketCalendarResponse, market, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_status(self, async_client: AsyncBrapi) -> None:
        market = await async_client.v2.market.status()
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    async def test_method_status_with_all_params(self, async_client: AsyncBrapi) -> None:
        market = await async_client.v2.market.status(
            format="json",
        )
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    async def test_raw_response_status(self, async_client: AsyncBrapi) -> None:
        response = await async_client.v2.market.with_raw_response.status()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        market = await response.parse()
        assert_matches_type(MarketStatusResponse, market, path=["response"])

    @parametrize
    async def test_streaming_response_status(self, async_client: AsyncBrapi) -> None:
        async with async_client.v2.market.with_streaming_response.status() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            market = await response.parse()
            assert_matches_type(MarketStatusResponse, market, path=["response"])

        assert cast(Any, response.is_closed) is True

# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ...types.v2 import market_status_params, market_calendar_params
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.v2.market_status_response import MarketStatusResponse
from ...types.v2.market_calendar_response import MarketCalendarResponse

__all__ = ["MarketResource", "AsyncMarketResource"]


class MarketResource(SyncAPIResource):
    """
    Ferramentas auxiliares para descobrir ativos disponíveis e verificar a saúde da API.
    """

    @cached_property
    def with_raw_response(self) -> MarketResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/brapi-dev/brapi-python#accessing-raw-response-data-eg-headers
        """
        return MarketResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MarketResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/brapi-dev/brapi-python#with_streaming_response
        """
        return MarketResourceWithStreamingResponse(self)

    def calendar(
        self,
        *,
        year: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MarketCalendarResponse:
        """
        Dias úteis sem pregão no mercado de ações da B3 em um ano: feriados nacionais,
        dias sem pregão definidos pela bolsa e pregões com horário reduzido.

        Use para saber se uma data tem pregão, contar dias úteis e agendar rotinas.

        Fins de semana não entram na lista. Uma data fora da lista, de segunda a sexta,
        tem pregão. Na Quarta-feira de Cinzas a negociação começa às 13h, e
        `sessionStart` traz esse horário.

        Não exige token. Para saber se o mercado está aberto agora, use o
        [status do mercado](https://brapi.dev/docs/mercado/status).

        Args:
          year: Ano do calendário, de 2000 até dois anos à frente. Padrão: ano atual.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/market/calendar",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"year": year}, market_calendar_params.MarketCalendarParams),
            ),
            cast_to=MarketCalendarResponse,
        )

    def status(
        self,
        *,
        format: Literal["json"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MarketStatusResponse:
        """
        Mostra se o mercado de ações da B3 está aberto agora, a fase do pregão e os
        próximos horários de abertura e de fechamento.

        Use para exibir "mercado aberto" ou "mercado fechado" e para decidir quando
        atualizar cotações.

        Os horários seguem a grade da B3 para o mercado à vista: pré-abertura às 9h45,
        negociação a partir das 10h e call de fechamento nos 5 minutos finais. Quando os
        Estados Unidos estão em horário de verão, o pregão termina às 17h. No resto do
        ano, ele termina às 18h. O after-market não entra no status.

        Não exige token. Para a lista de feriados, use o
        [calendário de pregões](https://brapi.dev/docs/mercado/calendario).

        Args:
          format: Formato da resposta. Só aceita json.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/market/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"format": format}, market_status_params.MarketStatusParams),
            ),
            cast_to=MarketStatusResponse,
        )


class AsyncMarketResource(AsyncAPIResource):
    """
    Ferramentas auxiliares para descobrir ativos disponíveis e verificar a saúde da API.
    """

    @cached_property
    def with_raw_response(self) -> AsyncMarketResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/brapi-dev/brapi-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMarketResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMarketResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/brapi-dev/brapi-python#with_streaming_response
        """
        return AsyncMarketResourceWithStreamingResponse(self)

    async def calendar(
        self,
        *,
        year: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MarketCalendarResponse:
        """
        Dias úteis sem pregão no mercado de ações da B3 em um ano: feriados nacionais,
        dias sem pregão definidos pela bolsa e pregões com horário reduzido.

        Use para saber se uma data tem pregão, contar dias úteis e agendar rotinas.

        Fins de semana não entram na lista. Uma data fora da lista, de segunda a sexta,
        tem pregão. Na Quarta-feira de Cinzas a negociação começa às 13h, e
        `sessionStart` traz esse horário.

        Não exige token. Para saber se o mercado está aberto agora, use o
        [status do mercado](https://brapi.dev/docs/mercado/status).

        Args:
          year: Ano do calendário, de 2000 até dois anos à frente. Padrão: ano atual.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/market/calendar",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"year": year}, market_calendar_params.MarketCalendarParams),
            ),
            cast_to=MarketCalendarResponse,
        )

    async def status(
        self,
        *,
        format: Literal["json"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MarketStatusResponse:
        """
        Mostra se o mercado de ações da B3 está aberto agora, a fase do pregão e os
        próximos horários de abertura e de fechamento.

        Use para exibir "mercado aberto" ou "mercado fechado" e para decidir quando
        atualizar cotações.

        Os horários seguem a grade da B3 para o mercado à vista: pré-abertura às 9h45,
        negociação a partir das 10h e call de fechamento nos 5 minutos finais. Quando os
        Estados Unidos estão em horário de verão, o pregão termina às 17h. No resto do
        ano, ele termina às 18h. O after-market não entra no status.

        Não exige token. Para a lista de feriados, use o
        [calendário de pregões](https://brapi.dev/docs/mercado/calendario).

        Args:
          format: Formato da resposta. Só aceita json.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/market/status",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"format": format}, market_status_params.MarketStatusParams),
            ),
            cast_to=MarketStatusResponse,
        )


class MarketResourceWithRawResponse:
    def __init__(self, market: MarketResource) -> None:
        self._market = market

        self.calendar = to_raw_response_wrapper(
            market.calendar,
        )
        self.status = to_raw_response_wrapper(
            market.status,
        )


class AsyncMarketResourceWithRawResponse:
    def __init__(self, market: AsyncMarketResource) -> None:
        self._market = market

        self.calendar = async_to_raw_response_wrapper(
            market.calendar,
        )
        self.status = async_to_raw_response_wrapper(
            market.status,
        )


class MarketResourceWithStreamingResponse:
    def __init__(self, market: MarketResource) -> None:
        self._market = market

        self.calendar = to_streamed_response_wrapper(
            market.calendar,
        )
        self.status = to_streamed_response_wrapper(
            market.status,
        )


class AsyncMarketResourceWithStreamingResponse:
    def __init__(self, market: AsyncMarketResource) -> None:
        self._market = market

        self.calendar = async_to_streamed_response_wrapper(
            market.calendar,
        )
        self.status = async_to_streamed_response_wrapper(
            market.status,
        )

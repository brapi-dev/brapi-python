# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from .fip import (
    FipResource,
    AsyncFipResource,
    FipResourceWithRawResponse,
    AsyncFipResourceWithRawResponse,
    FipResourceWithStreamingResponse,
    AsyncFipResourceWithStreamingResponse,
)
from .nav import (
    NavResource,
    AsyncNavResource,
    NavResourceWithRawResponse,
    AsyncNavResourceWithRawResponse,
    NavResourceWithStreamingResponse,
    AsyncNavResourceWithStreamingResponse,
)
from .fidc import (
    FidcResource,
    AsyncFidcResource,
    FidcResourceWithRawResponse,
    AsyncFidcResourceWithRawResponse,
    FidcResourceWithStreamingResponse,
    AsyncFidcResourceWithStreamingResponse,
)
from .fiagro import (
    FiagroResource,
    AsyncFiagroResource,
    FiagroResourceWithRawResponse,
    AsyncFiagroResourceWithRawResponse,
    FiagroResourceWithStreamingResponse,
    AsyncFiagroResourceWithStreamingResponse,
)
from .crowding import (
    CrowdingResource,
    AsyncCrowdingResource,
    CrowdingResourceWithRawResponse,
    AsyncCrowdingResourceWithRawResponse,
    CrowdingResourceWithStreamingResponse,
    AsyncCrowdingResourceWithStreamingResponse,
)
from .holdings import (
    HoldingsResource,
    AsyncHoldingsResource,
    HoldingsResourceWithRawResponse,
    AsyncHoldingsResourceWithRawResponse,
    HoldingsResourceWithStreamingResponse,
    AsyncHoldingsResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ....types.v2 import (
    fund_list_params,
    fund_holders_params,
    fund_profile_params,
    fund_exposure_params,
    fund_screener_params,
    fund_dividends_params,
    fund_portfolio_params,
    fund_indicators_params,
)
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.v2.fund_list_response import FundListResponse
from ....types.v2.fund_holders_response import FundHoldersResponse
from ....types.v2.fund_profile_response import FundProfileResponse
from ....types.v2.fund_exposure_response import FundExposureResponse
from ....types.v2.fund_screener_response import FundScreenerResponse
from ....types.v2.fund_dividends_response import FundDividendsResponse
from ....types.v2.fund_portfolio_response import FundPortfolioResponse
from ....types.v2.fund_indicators_response import FundIndicatorsResponse

__all__ = ["FundsResource", "AsyncFundsResource"]


class FundsResource(SyncAPIResource):
    """
    Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
    """

    @cached_property
    def nav(self) -> NavResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return NavResource(self._client)

    @cached_property
    def holdings(self) -> HoldingsResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return HoldingsResource(self._client)

    @cached_property
    def crowding(self) -> CrowdingResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return CrowdingResource(self._client)

    @cached_property
    def fiagro(self) -> FiagroResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FiagroResource(self._client)

    @cached_property
    def fidc(self) -> FidcResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FidcResource(self._client)

    @cached_property
    def fip(self) -> FipResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FipResource(self._client)

    @cached_property
    def with_raw_response(self) -> FundsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/brapi-dev/brapi-python#accessing-raw-response-data-eg-headers
        """
        return FundsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FundsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/brapi-dev/brapi-python#with_streaming_response
        """
        return FundsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        etf_category: Literal["fixed-income", "equity", "crypto", "real-estate"] | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        search: str | Omit = omit,
        sort_by: str | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        status: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundListResponse:
        """
        Lista fundos brasileiros com dados disponíveis: FII, FIAGRO, FI-Infra, FIF,
        FIDC, FIP e outros. Cada item traz ticker, CNPJ, tipo, classificações,
        administrador, gestor e os últimos indicadores disponíveis.

        Para ETFs, `etfCategory` separa renda fixa, renda variável, criptoativos e
        imobiliário. Consulte cotações e preços históricos nos endpoints de ações. A
        presença no catálogo de tickers não garante indicadores de fundos.

        `updatedAt` informa a atualização do cadastro. `priceDate` informa a data do
        preço. `asOfDate` informa a data da cota e do patrimônio. Os indicadores não têm
        a mesma frequência das cotações.

        Use para descobrir o tipo de um fundo, achar um CNPJ ou filtrar fundos por tipo.

        Busque por `symbols`, `cnpjs` ou `search`. O `search` procura no ticker, no
        nome, na razão social, no ISIN e no CNPJ. Acentos não fazem diferença:
        `previdencia` encontra `Previdência`.

        Os tipos `fiinfra` e `fiagro` equivalem a `fi-infra` e `fi-agro` no catálogo de
        tickers.

        Nem todo ticker terminado em 11 é FII. `JURO11` é FI-Infra e não responde nos
        [endpoints de FIIs](https://brapi.dev/docs/fiis).

        `sortBy` aceita `symbol`, `name`, `assetType`, `price`, `navPerShare`,
        `priceToNav`, `totalInvestors` e `updatedAt`. O padrão é `updatedAt`.

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          etf_category: Categoria do ETF. Só traz ETFs.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          search: Texto buscado no ticker, nome, razão social, ISIN ou CNPJ.

          sort_by: Campo usado na ordenação.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`).

          status: Situação do fundo no cadastro da CVM: `Em Funcionamento Normal`,
              `Fase Pré-Operacional`, `Em Liquidação` ou `Cancelado`. Um fundo encerrado
              aparece como `Cancelado`.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "etf_category": etf_category,
                        "limit": limit,
                        "page": page,
                        "search": search,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "status": status,
                        "symbols": symbols,
                    },
                    fund_list_params.FundListParams,
                ),
            ),
            cast_to=FundListResponse,
        )

    def dividends(
        self,
        *,
        asset_type: Literal["etf", "fiagro", "fiinfra", "fif", "fidc", "fip", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        end_date: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        sort_by: Literal["lastDatePrior", "paymentDate", "declaredDate", "symbol", "rate"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        start_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundDividendsResponse:
        """
        Dividendos e rendimentos de ETFs, FIAGRO, FI-Infra, FIF, FIDC e FIP listados.
        Cada evento traz data de declaração, data-com (`lastDatePrior`), data ex quando
        existe, data de pagamento, valor por cota e rótulo.

        Use para calcular renda, montar calendários de pagamento e comparar rendimentos.

        Os filtros `startDate` e `endDate` usam `paymentDate`. Sem `symbols` e `cnpjs`,
        a resposta traz todos os fundos.

        FIIs ficam em [dividendos de FIIs](https://brapi.dev/docs/fiis/dividendos). Um
        ticker de FII neste endpoint retorna erro 400.

        O histórico começa no primeiro evento verificável de cada fundo. Não há data
        inicial única. As fontes são documentos da CVM e comunicados de administradores
        e gestores. Eventos de tickers antigos continuam depois de um renome. A brapi
        não estima datas de pagamento. A revisão é mensal.

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          end_date: Data final no formato YYYY-MM-DD.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          sort_by: Campo usado na ordenação.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`).

          start_date: Data inicial no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/dividends",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "end_date": end_date,
                        "limit": limit,
                        "page": page,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "start_date": start_date,
                        "symbols": symbols,
                    },
                    fund_dividends_params.FundDividendsParams,
                ),
            ),
            cast_to=FundDividendsResponse,
        )

    def exposure(
        self,
        *,
        positions: str,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundExposureResponse:
        """
        A exposição final de uma carteira de ativos: cada item abre até os ativos
        finais, e o resultado junta tudo por empresa, país, setor e classe de ativo.

        Use para saber quanto uma carteira tem, no total, em uma empresa (NVIDIA pelo
        WRLD11, pelo IVVB11 e pelo NVDC34), em um país ou em um setor.

        Informe `positions` com até 200 itens: tickers de ações, units, BDRs, ETFs, BDRs
        de ETF, ou CNPJs de fundos, cada um com o valor em reais (`PETR4:3000`) ou o
        peso (`PETR4:30%`).

        Como cada item abre:

        - Fundo ou ETF brasileiro: pela carteira mensal do fundo, abrindo os fundos que
          ele tem, como em `/api/v2/funds/holdings`.
        - BDR de ETF: pela carteira do ETF no exterior, dos relatórios públicos dos
          fundos. BDRs de ouro, prata e criptoativos viram o próprio ativo.
        - Ação, unit ou BDR de empresa: a própria empresa. Uma ação direta soma com a
          mesma empresa dentro dos fundos.

        `companies` junta as classes de ações de uma empresa e os BDRs dela, quando a
        ligação é conhecida. `paths` mostra quanto vem de cada item, até 10 itens;
        `pathsCount` conta todos. `totals` e `assetClasses` fecham 100%.

        `coverage.unresolved` lista as 50 maiores partes que não abrem (fundos sem
        carteira, posições confidenciais, fundos pequenos demais para abrir), com o
        motivo e o peso; `coverage.otherUnresolved` soma o resto. Os fundos de todos os
        itens dividem um limite de posições: os de maior peso na carteira abrem
        primeiro. As carteiras têm datas diferentes: `coverage.oldestReferenceDate` traz
        a mais antiga.

        Plano Pro.

        Args:
          positions: Itens separados por vírgula, até 200: ticker ou CNPJ, com o valor em reais
              (`WRLD11:10000`) ou o peso (`WRLD11:30%`). Sem valor, o item recebe a média dos
              outros; sem nenhum valor, todos têm o mesmo peso. Use ponto como separador
              decimal.

          limit: Empresas por página. Padrão 50, máximo 500.

          page: Página, a partir de 1.

          reference_date: Data no formato YYYY-MM-DD. Traz o mês mais recente até esta data. Sem ela, traz
              o mês mais recente.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/exposure",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "positions": positions,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                    },
                    fund_exposure_params.FundExposureParams,
                ),
            ),
            cast_to=FundExposureResponse,
        )

    def holders(
        self,
        *,
        asset_class: str | Omit = omit,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpj: str | Omit = omit,
        include: str | Omit = omit,
        issuer: Literal["true", "false"] | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        scope: Literal["direct", "indirect", "all"] | Omit = omit,
        sort_by: Literal["marketValue", "weightPercent", "bought", "sold"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        symbol: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundHoldersResponse:
        """
        Fundos que têm um ativo em carteira, com o valor e o peso da posição em cada
        fundo. Os dados vêm da carteira mensal que os fundos entregam à CVM.

        Use para ver quais fundos e ETFs compram uma ação, quais têm ações ou dívida de
        uma empresa, ou quais fundos têm cotas de outro fundo.

        Informe `symbol` (ticker na bolsa, como `PETR4`) ou `cnpj`. O CNPJ de um fundo
        traz quem tem cotas dele. O CNPJ de uma empresa traz quem tem as ações dela
        (todos os tickers, como `PETR3` e `PETR4`), as debêntures e os outros títulos de
        dívida que ela emitiu. Com `issuer=true`, um ticker de ação faz o mesmo que o
        CNPJ da empresa. `asset.type` diz como o ativo foi lido e `asset.symbols` lista
        os tickers buscados.

        Cada fundo aparece uma vez, com os valores somados. `positions` mostra cada
        ativo da posição. Use `assetClass=equity` para ver só as ações.

        Por padrão (`scope=direct`), só posições diretas: um fundo que tem o ativo por
        meio de outro fundo não aparece. Ações próprias e emprestadas somam uma posição.
        Derivativos, valores a pagar e posições confidenciais não aparecem.

        Fundos que têm o ativo por meio de outros fundos: use `scope=indirect` (só
        esses) ou `scope=all` (os dois). O caminho passa por fundos de fundos, ETFs,
        BDRs de ETF e os fundos do exterior por trás deles. Assim, um fundo que tem
        WRLD11 aparece entre os que têm NVIDIA (NVDC34). Um BDR de empresa também busca
        a ação no exterior: as ações da NVIDIA que os fundos têm fora do país e dentro
        dos fundos do exterior.

        Com `scope=indirect` ou `all`:

        - `marketValue` e `weightPercent` trazem a exposição total do fundo ao ativo,
          direta mais indireta. `directValue` e `directWeightPercent` trazem só a
          posição direta, e `indirectValue` a parte por meio de outros fundos.
        - `paths` traz os 3 caminhos de maior valor, cada um com os fundos no caminho
          (`via`), o peso e o valor. A posição direta é o caminho com `via` vazio.
        - A mesma posição aparece em cada fundo acima dela, então a soma dos fundos
          conta a posição mais de uma vez. `summary.totalValue` conta cada posição uma
          vez. `summary` traz também quantos fundos têm o ativo só direto, só indireto
          ou dos dois jeitos.
        - `change`, `sortBy=bought`, `sortBy=sold` e `include=movers` continuam sobre a
          posição direta. `include=direct` traz também `topDirect`: as maiores posições
          diretas, na mesma resposta. O valor indireto muda quando um fundo no meio do
          caminho negocia, e isso não é compra nem venda do fundo.
          `previousIndirectValue` traz o valor indireto do mês anterior.
        - Um fundo só abre outro a partir de 0,01% do patrimônio e até 5 níveis.
          Posições confidenciais nunca abrem. Os fundos do exterior publicam a carteira
          a cada trimestre: `summary.oldestReferenceDate` traz a data mais antiga usada.

        Sem `referenceDate`, a resposta traz o mês mais recente que a maioria dos fundos
        já entregou: os fundos entregam a carteira ao longo de semanas.

        Quem comprou e quem vendeu: `change` compara cada fundo com o mês anterior com
        carteiras (`previousReferenceDate`). `change.changeValue` estima o valor
        comprado ou vendido pela diferença de quantidade vezes o preço do mês, então a
        alta ou a queda do preço não conta. A quantidade do mês anterior é ajustada por
        desdobramentos, grupamentos e bonificações. Use `sortBy=bought` para os maiores
        compradores e `sortBy=sold` para os maiores vendedores, inclusive os que zeraram
        a posição. Com `include=movers`, a mesma resposta traz também `topBuyers` e
        `topSellers`. `summary` traz quantos fundos compraram e venderam e o saldo do
        mês. Uma linha com quantidade e valor zerados conta como posição zerada.

        Um fundo que ainda não entregou a carteira do mês não conta como venda. Um fundo
        sem carteira no mês anterior, ou com posições confidenciais da mesma classe do
        ativo em um dos dois meses, fica com `change.status` `unknown` e não entra nos
        totais. Quando um evento muda a quantidade de ações sem fator conhecido (como
        incorporação ou redução de capital), `change` e os totais vêm `null`.

        `return12mPercent` traz a variação do valor da cota de cada fundo nos 12 meses
        até `referenceDate`, sem os rendimentos distribuídos.

        Plano Pro.

        Args:
          asset_class: Só posições destas classes de ativo, separadas por vírgula. Ex.: `equity` para
              só ações de uma empresa.

          asset_type: Só fundos deste tipo. Ex.: `etf`.

          cnpj: CNPJ de um fundo, para ver quais fundos têm cotas dele, ou de uma empresa, para
              ver quais fundos têm ações ou dívida dela. Use `symbol` ou `cnpj`, não os dois.

          include: Listas extras na mesma resposta, separadas por vírgula, até `limit` de cada.
              `movers` traz `topBuyers` e `topSellers`: os maiores compradores e vendedores do
              mês. `direct`, com `scope=indirect` ou `all`, traz `topDirect`: as maiores
              posições diretas.

          issuer: `true` troca o ticker de `symbol` por todos os ativos da empresa: ações, units,
              debêntures e outros títulos de dívida. Padrão `false`.

          limit: Fundos por página. Padrão 20, máximo 100.

          page: Página, a partir de 1.

          reference_date: Data no formato YYYY-MM-DD. Traz o mês mais recente até esta data. Sem ela, traz
              o mês mais recente que a maioria dos fundos já entregou.

          scope:
              `direct` (padrão): fundos que têm o ativo na própria carteira. `indirect`:
              fundos que têm o ativo por meio de outros fundos (fundos de fundos, ETFs, BDRs
              de ETF e os fundos do exterior por trás deles). `all`: os dois. Com `indirect` e
              `all`, `marketValue` e `weightPercent` trazem a exposição total do fundo, e cada
              fundo traz `directValue`, `indirectValue` e `paths`.

          sort_by: `marketValue` (padrão) ou `weightPercent` listam os fundos que têm o ativo.
              `bought` lista só os fundos que compraram no mês, pelo valor comprado
              (`change.changeValue`). `sold` lista só os que venderam, inclusive os que
              zeraram a posição, pelo valor vendido.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`, padrão). Com `bought` e `sold`,
              `desc` traz primeiro as maiores compras ou vendas.

          symbol: Ticker do ativo na bolsa. Ex.: PETR4.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/holders",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_class": asset_class,
                        "asset_type": asset_type,
                        "cnpj": cnpj,
                        "include": include,
                        "issuer": issuer,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                        "scope": scope,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "symbol": symbol,
                    },
                    fund_holders_params.FundHoldersParams,
                ),
            ),
            cast_to=FundHoldersResponse,
        )

    def indicators(
        self,
        *,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundIndicatorsResponse:
        """
        Indicadores mais recentes de um ou mais fundos: preço de mercado, valor
        patrimonial por cota (`navPerShare`), a razão entre os dois, patrimônio, ativos
        e número de cotistas.

        Use para comparar preço e valor patrimonial, medir ágio ou deságio e ver o
        tamanho do fundo.

        `priceDate` é a data do último fechamento. `asOfDate` é a data do informe com a
        cota e o patrimônio, que costuma chegar dias depois do pregão.

        Um fundo com subclasses tem uma cota para cada uma. Use `subclasses`, que traz o
        código da CVM, o nome e a última cota de cada subclasse. Nesses fundos,
        `navPerShare` fica na última cota única, com a data em `asOfDate`, ou vem
        `null`.

        Informe `symbols` ou `cnpjs`. Se você não tem o identificador, use a
        [lista de fundos](https://brapi.dev/docs/fundos/listagem).

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/indicators",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "symbols": symbols,
                    },
                    fund_indicators_params.FundIndicatorsParams,
                ),
            ),
            cast_to=FundIndicatorsResponse,
        )

    def portfolio(
        self,
        *,
        cnpjs: str | Omit = omit,
        include: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundPortfolioResponse:
        """Carteira de fundos FI e FIF, do arquivo CDA da CVM.

        As posições vêm agrupadas em
        títulos públicos, cotas de fundos, crédito privado, ativos listados, recebíveis
        e valores a pagar.

        Use para ver onde o fundo investe e qual o peso de cada grupo de ativos.

        Informe `symbols` ou `cnpjs`. Sem `referenceDate`, a resposta traz a carteira
        mais recente.

        Filtre os grupos com `include`: `publicBonds`, `fundHoldings`, `creditAssets`,
        `listedSecurities`, `receivables` e `payables`.

        Posições confidenciais aparecem só no total, em `confidentialSummary`.

        A CVM publica o CDA com meses de atraso. Mostre `referenceDate` junto do dado.

        Plano Pro.

        Args:
          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          include: Grupos de ativos separados por vírgula. Ex.: publicBonds,creditAssets.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          reference_date: Mês de referência no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/portfolio",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cnpjs": cnpjs,
                        "include": include,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                        "symbols": symbols,
                    },
                    fund_portfolio_params.FundPortfolioParams,
                ),
            ),
            cast_to=FundPortfolioResponse,
        )

    def profile(
        self,
        *,
        cnpjs: str | Omit = omit,
        end_date: str | Omit = omit,
        include: str | Omit = omit,
        reference_date: str | Omit = omit,
        start_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundProfileResponse:
        """
        Perfil mensal de fundos FI e FIF, conforme a CVM: distribuição de cotistas,
        medidas de risco, liquidez, concentração e exposição a crédito privado.

        Use para ver se o fundo é de varejo ou institucional e quanto do patrimônio está
        em ativos de baixa liquidez.

        Informe `symbols` ou `cnpjs`. Sem filtro de data, a resposta traz o perfil mais
        recente de cada fundo.

        Plano Pro.

        Args:
          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          end_date: Data final no formato YYYY-MM-DD.

          reference_date: Mês de referência no formato YYYY-MM-DD.

          start_date: Data inicial no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/profile",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cnpjs": cnpjs,
                        "end_date": end_date,
                        "include": include,
                        "reference_date": reference_date,
                        "start_date": start_date,
                        "symbols": symbols,
                    },
                    fund_profile_params.FundProfileParams,
                ),
            ),
            cast_to=FundProfileResponse,
        )

    def screener(
        self,
        *,
        anbima_classification: str | Omit = omit,
        asset_type: Literal["fii", "fiagro", "fiinfra", "etf", "fidc", "fip", "fif", "unlisted"] | Omit = omit,
        average_daily_traded_value_max: float | Omit = omit,
        average_daily_traded_value_min: float | Omit = omit,
        change_percent_max: float | Omit = omit,
        change_percent_min: float | Omit = omit,
        classification: Literal["renda-fixa", "multimercado", "acoes", "cambial", "fmp-fgts"] | Omit = omit,
        dividend_yield_max: float | Omit = omit,
        dividend_yield_min: float | Omit = omit,
        equity_max: float | Omit = omit,
        equity_min: float | Omit = omit,
        etf_category: Literal["fixed-income", "equity", "crypto", "real-estate"] | Omit = omit,
        income_months12m_max: float | Omit = omit,
        income_months12m_min: float | Omit = omit,
        last_dividend_max: float | Omit = omit,
        last_dividend_min: float | Omit = omit,
        last_dividend_yield_max: float | Omit = omit,
        last_dividend_yield_min: float | Omit = omit,
        last_price_max: float | Omit = omit,
        last_price_min: float | Omit = omit,
        limit: int | Omit = omit,
        manager: str | Omit = omit,
        market_cap_max: float | Omit = omit,
        market_cap_min: float | Omit = omit,
        nav_per_share_max: float | Omit = omit,
        nav_per_share_min: float | Omit = omit,
        net_flow1m_max: float | Omit = omit,
        net_flow1m_min: float | Omit = omit,
        page: int | Omit = omit,
        price_change12m_max: float | Omit = omit,
        price_change12m_min: float | Omit = omit,
        price_to_nav_max: float | Omit = omit,
        price_to_nav_min: float | Omit = omit,
        return12m_max: float | Omit = omit,
        return12m_min: float | Omit = omit,
        return1m_max: float | Omit = omit,
        return1m_min: float | Omit = omit,
        return36m_max: float | Omit = omit,
        return36m_min: float | Omit = omit,
        return_day_max: float | Omit = omit,
        return_day_min: float | Omit = omit,
        return_ytd_max: float | Omit = omit,
        return_ytd_min: float | Omit = omit,
        search: str | Omit = omit,
        segment: str | Omit = omit,
        segment_type: Literal["tijolo", "papel", "hibrido", "fof"] | Omit = omit,
        sort_by: Literal[
            "symbol",
            "name",
            "lastPrice",
            "changePercent",
            "volume",
            "averageDailyTradedValue",
            "marketCap",
            "dividendYield",
            "lastDividend",
            "lastDividendYield",
            "incomeMonths12m",
            "navPerShare",
            "priceToNav",
            "equity",
            "totalInvestors",
            "priceChange12m",
            "totalFeePercent",
            "cnpj",
            "returnDay",
            "return1m",
            "returnYtd",
            "return12m",
            "return36m",
            "netFlow1m",
        ]
        | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        total_fee_percent_max: float | Omit = omit,
        total_fee_percent_min: float | Omit = omit,
        total_investors_max: float | Omit = omit,
        total_investors_min: float | Omit = omit,
        volume_max: float | Omit = omit,
        volume_min: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundScreenerResponse:
        """Filtra e ordena os fundos de investimento por indicadores.

        Uma chamada percorre
        todos os fundos.

        Sem `assetType`, ou com um tipo listado, a busca cobre os fundos negociados na
        B3 (FIIs, Fiagros, FI-Infra, ETFs, FIDCs e FIPs), por preço, rendimentos, P/VP,
        liquidez, patrimônio e cotistas. Para FIIs, `segmentType` separa tijolo, papel,
        fundos de fundos e híbridos, e `segment` usa o segmento do cadastro da CVM. Para
        ETFs, `etfCategory` separa renda fixa, renda variável, cripto e imobiliário.

        Com `assetType=unlisted`, a busca cobre os fundos sem ticker na B3,
        identificados pelo CNPJ (renda fixa, multimercado, ações, previdência), por
        rentabilidade, patrimônio, cotistas e captação. Entram os fundos com situação
        "Em Funcionamento Normal" na CVM que enviaram o informe diário nos últimos 20
        dias. `classification` usa a classe da CVM, `anbimaClassification` busca parte
        da classificação ANBIMA e `manager` busca parte do nome do gestor. Cada item
        traz `cnpj` em vez de `symbol`.

        Um filtro ou uma ordenação de um só grupo de fundos responde 400 no outro grupo.

        Cada indicador aceita `{chave}Min` e `{chave}Max`. Os limites são inclusivos e
        usam a mesma unidade da resposta: 10% é `0.1`. Um filtro remove os fundos sem o
        dado. Na ordenação, os nulos ficam no fim.

        Exemplos:

        - FIIs de papel com dividend yield de pelo menos 12% e P/VP até 0,95:
          `?assetType=fii&segmentType=papel&dividendYieldMin=0.12&priceToNavMax=0.95&sortBy=dividendYield`
        - ETFs de renda fixa pela menor taxa:
          `?assetType=etf&etfCategory=fixed-income&sortBy=totalFeePercent&sortOrder=asc`
        - Fundos de previdência de renda fixa pela maior rentabilidade em 12 meses:
          `?assetType=unlisted&classification=renda-fixa&anbimaClassification=Previdência&sortBy=return12m`
        - Fundos cujo CNPJ começa com 12.345.678:
          `?assetType=unlisted&search=12.345.678`

        `dividendYield` soma só os rendimentos dos últimos 12 meses pela data-com, sem
        amortizações, e divide pelo último preço. `priceToNav` usa o último preço e o
        valor patrimonial por cota do último informe. `averageDailyTradedValue` divide o
        valor negociado nos últimos 30 dias pelos pregões do período.

        Os dados dos fundos sem ticker vêm do informe diário que os fundos enviam à CVM.
        Ele costuma chegar com 1 a 3 dias úteis de atraso: `navDate` mostra a data do
        último informe de cada fundo. As rentabilidades são a variação da cota: brutas
        de imposto de renda e líquidas de taxas. Uma rentabilidade é nula quando falta a
        cota inicial ou quando a cota muda mais de 10 vezes no período, o que indica
        desdobramento ou grupamento de cotas.

        Plano Pro.

        Indicadores dos fundos listados:

        | Indicador                  | Chave                     | Unidade                    |
        | -------------------------- | ------------------------- | -------------------------- |
        | Preço                      | `lastPrice`               | reais                      |
        | Variação no dia            | `changePercent`           | porcentagem (2.81 = 2,81%) |
        | Volume                     | `volume`                  | quantidade                 |
        | Liquidez diária            | `averageDailyTradedValue` | reais                      |
        | Valor de mercado           | `marketCap`               | reais                      |
        | Dividend yield 12m         | `dividendYield`           | fração (0.06 = 6%)         |
        | Último rendimento          | `lastDividend`            | reais                      |
        | Yield do último rendimento | `lastDividendYield`       | fração (0.06 = 6%)         |
        | Meses com rendimento       | `incomeMonths12m`         | quantidade                 |
        | Valor patrimonial/cota     | `navPerShare`             | reais                      |
        | P/VP                       | `priceToNav`              | múltiplo                   |
        | Patrimônio líquido         | `equity`                  | reais                      |
        | Cotistas                   | `totalInvestors`          | quantidade                 |
        | Variação em 12 meses       | `priceChange12m`          | fração (0.06 = 6%)         |
        | Taxa total                 | `totalFeePercent`         | porcentagem (2.81 = 2,81%) |

        Indicadores dos fundos sem ticker (`assetType=unlisted`):

        | Indicador                 | Chave            | Unidade            |
        | ------------------------- | ---------------- | ------------------ |
        | Valor da cota             | `navPerShare`    | reais              |
        | Variação no dia           | `returnDay`      | fração (0.06 = 6%) |
        | Rentabilidade em 1 mês    | `return1m`       | fração (0.06 = 6%) |
        | Rentabilidade no ano      | `returnYtd`      | fração (0.06 = 6%) |
        | Rentabilidade em 12 meses | `return12m`      | fração (0.06 = 6%) |
        | Rentabilidade em 36 meses | `return36m`      | fração (0.06 = 6%) |
        | Patrimônio líquido        | `equity`         | reais              |
        | Cotistas                  | `totalInvestors` | quantidade         |
        | Captação líquida em 1 mês | `netFlow1m`      | reais              |

        Args:
          anbima_classification:
              Parte da classificação ANBIMA, sem diferença de maiúsculas e acentos. Exemplos:
              Previdência, Exterior, Crédito Livre. Só com `assetType=unlisted`.

          asset_type: Tipo do fundo listado: fii, fiagro, fiinfra, etf, fidc, fip ou fif. Sem ele,
              todos os fundos listados. `unlisted` troca para os fundos sem ticker na bolsa,
              por CNPJ.

          average_daily_traded_value_max: Liquidez diária: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          average_daily_traded_value_min: Liquidez diária: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          change_percent_max: Variação no dia: valor máximo, inclusive. Unidade: porcentagem (2.81 = 2,81%).
              Só para fundos listados.

          change_percent_min: Variação no dia: valor mínimo, inclusive. Unidade: porcentagem (2.81 = 2,81%).
              Só para fundos listados.

          classification: Classe do fundo na CVM: renda-fixa, multimercado, acoes, cambial ou fmp-fgts. Só
              com `assetType=unlisted`.

          dividend_yield_max: Dividend yield 12m: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          dividend_yield_min: Dividend yield 12m: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          equity_max: Patrimônio líquido: valor máximo, inclusive. Unidade: reais.

          equity_min: Patrimônio líquido: valor mínimo, inclusive. Unidade: reais.

          etf_category: Categoria do ETF pela lista da bolsa: fixed-income, equity, crypto ou
              real-estate. Só para fundos listados.

          income_months12m_max: Meses com rendimento: valor máximo, inclusive. Unidade: quantidade. Só para
              fundos listados.

          income_months12m_min: Meses com rendimento: valor mínimo, inclusive. Unidade: quantidade. Só para
              fundos listados.

          last_dividend_max: Último rendimento: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          last_dividend_min: Último rendimento: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          last_dividend_yield_max: Yield do último rendimento: valor máximo, inclusive. Unidade: fração (0.06 =
              6%). Só para fundos listados.

          last_dividend_yield_min: Yield do último rendimento: valor mínimo, inclusive. Unidade: fração (0.06 =
              6%). Só para fundos listados.

          last_price_max: Preço: valor máximo, inclusive. Unidade: reais. Só para fundos listados.

          last_price_min: Preço: valor mínimo, inclusive. Unidade: reais. Só para fundos listados.

          limit: Itens por página. Máximo: 200.

          manager: Parte do nome do gestor, sem diferença de maiúsculas e acentos. Só com
              `assetType=unlisted`.

          market_cap_max: Valor de mercado: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          market_cap_min: Valor de mercado: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          nav_per_share_max: Valor patrimonial/cota: valor máximo, inclusive. Unidade: reais.

          nav_per_share_min: Valor patrimonial/cota: valor mínimo, inclusive. Unidade: reais.

          net_flow1m_max: Captação líquida em 1 mês: valor máximo, inclusive. Unidade: reais. Só com
              `assetType=unlisted`.

          net_flow1m_min: Captação líquida em 1 mês: valor mínimo, inclusive. Unidade: reais. Só com
              `assetType=unlisted`.

          page: Número da página. Começa em 1.

          price_change12m_max: Variação em 12 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          price_change12m_min: Variação em 12 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          price_to_nav_max: P/VP: valor máximo, inclusive. Unidade: múltiplo. Só para fundos listados.

          price_to_nav_min: P/VP: valor mínimo, inclusive. Unidade: múltiplo. Só para fundos listados.

          return12m_max: Rentabilidade em 12 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return12m_min: Rentabilidade em 12 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return1m_max: Rentabilidade em 1 mês: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return1m_min: Rentabilidade em 1 mês: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return36m_max: Rentabilidade em 36 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return36m_min: Rentabilidade em 36 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return_day_max: Variação no dia: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só com
              `assetType=unlisted`.

          return_day_min: Variação no dia: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só com
              `assetType=unlisted`.

          return_ytd_max: Rentabilidade no ano: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return_ytd_min: Rentabilidade no ano: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          search: Parte do ticker ou do nome do fundo. Com `assetType=unlisted`, palavras do nome
              ou da razão social, em qualquer ordem e sem exigir termos como FIC, FIA ou
              "Fundo de Investimento"; números, com ou sem pontuação, buscam o início do CNPJ.

          segment: Segmento do FII no cadastro da CVM, como Logística, Shoppings, Escritórios ou
              Títulos e Val. Mob. Nome exato, sem diferença de maiúsculas. Só para fundos
              listados.

          segment_type: Tipo do FII pelo último informe: tijolo (imóveis), papel (CRI, LCI e títulos),
              fof (cotas de outros FIIs) ou hibrido. Só para fundos listados.

          sort_by: Campo de ordenação: uma chave de métrica, `symbol` ou `name`; com
              `assetType=unlisted`, uma chave de indicador, `name` ou `cnpj`. Padrão:
              `averageDailyTradedValue`; com `assetType=unlisted`, `totalInvestors`. Valores
              nulos ficam no fim.

          sort_order: Ordem. Padrão: `desc`.

          total_fee_percent_max: Taxa total: valor máximo, inclusive. Unidade: porcentagem (2.81 = 2,81%). Só
              para fundos listados.

          total_fee_percent_min: Taxa total: valor mínimo, inclusive. Unidade: porcentagem (2.81 = 2,81%). Só
              para fundos listados.

          total_investors_max: Cotistas: valor máximo, inclusive. Unidade: quantidade.

          total_investors_min: Cotistas: valor mínimo, inclusive. Unidade: quantidade.

          volume_max: Volume: valor máximo, inclusive. Unidade: quantidade. Só para fundos listados.

          volume_min: Volume: valor mínimo, inclusive. Unidade: quantidade. Só para fundos listados.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/v2/funds/screener",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "anbima_classification": anbima_classification,
                        "asset_type": asset_type,
                        "average_daily_traded_value_max": average_daily_traded_value_max,
                        "average_daily_traded_value_min": average_daily_traded_value_min,
                        "change_percent_max": change_percent_max,
                        "change_percent_min": change_percent_min,
                        "classification": classification,
                        "dividend_yield_max": dividend_yield_max,
                        "dividend_yield_min": dividend_yield_min,
                        "equity_max": equity_max,
                        "equity_min": equity_min,
                        "etf_category": etf_category,
                        "income_months12m_max": income_months12m_max,
                        "income_months12m_min": income_months12m_min,
                        "last_dividend_max": last_dividend_max,
                        "last_dividend_min": last_dividend_min,
                        "last_dividend_yield_max": last_dividend_yield_max,
                        "last_dividend_yield_min": last_dividend_yield_min,
                        "last_price_max": last_price_max,
                        "last_price_min": last_price_min,
                        "limit": limit,
                        "manager": manager,
                        "market_cap_max": market_cap_max,
                        "market_cap_min": market_cap_min,
                        "nav_per_share_max": nav_per_share_max,
                        "nav_per_share_min": nav_per_share_min,
                        "net_flow1m_max": net_flow1m_max,
                        "net_flow1m_min": net_flow1m_min,
                        "page": page,
                        "price_change12m_max": price_change12m_max,
                        "price_change12m_min": price_change12m_min,
                        "price_to_nav_max": price_to_nav_max,
                        "price_to_nav_min": price_to_nav_min,
                        "return12m_max": return12m_max,
                        "return12m_min": return12m_min,
                        "return1m_max": return1m_max,
                        "return1m_min": return1m_min,
                        "return36m_max": return36m_max,
                        "return36m_min": return36m_min,
                        "return_day_max": return_day_max,
                        "return_day_min": return_day_min,
                        "return_ytd_max": return_ytd_max,
                        "return_ytd_min": return_ytd_min,
                        "search": search,
                        "segment": segment,
                        "segment_type": segment_type,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "total_fee_percent_max": total_fee_percent_max,
                        "total_fee_percent_min": total_fee_percent_min,
                        "total_investors_max": total_investors_max,
                        "total_investors_min": total_investors_min,
                        "volume_max": volume_max,
                        "volume_min": volume_min,
                    },
                    fund_screener_params.FundScreenerParams,
                ),
            ),
            cast_to=FundScreenerResponse,
        )


class AsyncFundsResource(AsyncAPIResource):
    """
    Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
    """

    @cached_property
    def nav(self) -> AsyncNavResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncNavResource(self._client)

    @cached_property
    def holdings(self) -> AsyncHoldingsResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncHoldingsResource(self._client)

    @cached_property
    def crowding(self) -> AsyncCrowdingResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncCrowdingResource(self._client)

    @cached_property
    def fiagro(self) -> AsyncFiagroResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFiagroResource(self._client)

    @cached_property
    def fidc(self) -> AsyncFidcResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFidcResource(self._client)

    @cached_property
    def fip(self) -> AsyncFipResource:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFipResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncFundsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/brapi-dev/brapi-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFundsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFundsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/brapi-dev/brapi-python#with_streaming_response
        """
        return AsyncFundsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        etf_category: Literal["fixed-income", "equity", "crypto", "real-estate"] | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        search: str | Omit = omit,
        sort_by: str | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        status: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundListResponse:
        """
        Lista fundos brasileiros com dados disponíveis: FII, FIAGRO, FI-Infra, FIF,
        FIDC, FIP e outros. Cada item traz ticker, CNPJ, tipo, classificações,
        administrador, gestor e os últimos indicadores disponíveis.

        Para ETFs, `etfCategory` separa renda fixa, renda variável, criptoativos e
        imobiliário. Consulte cotações e preços históricos nos endpoints de ações. A
        presença no catálogo de tickers não garante indicadores de fundos.

        `updatedAt` informa a atualização do cadastro. `priceDate` informa a data do
        preço. `asOfDate` informa a data da cota e do patrimônio. Os indicadores não têm
        a mesma frequência das cotações.

        Use para descobrir o tipo de um fundo, achar um CNPJ ou filtrar fundos por tipo.

        Busque por `symbols`, `cnpjs` ou `search`. O `search` procura no ticker, no
        nome, na razão social, no ISIN e no CNPJ. Acentos não fazem diferença:
        `previdencia` encontra `Previdência`.

        Os tipos `fiinfra` e `fiagro` equivalem a `fi-infra` e `fi-agro` no catálogo de
        tickers.

        Nem todo ticker terminado em 11 é FII. `JURO11` é FI-Infra e não responde nos
        [endpoints de FIIs](https://brapi.dev/docs/fiis).

        `sortBy` aceita `symbol`, `name`, `assetType`, `price`, `navPerShare`,
        `priceToNav`, `totalInvestors` e `updatedAt`. O padrão é `updatedAt`.

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          etf_category: Categoria do ETF. Só traz ETFs.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          search: Texto buscado no ticker, nome, razão social, ISIN ou CNPJ.

          sort_by: Campo usado na ordenação.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`).

          status: Situação do fundo no cadastro da CVM: `Em Funcionamento Normal`,
              `Fase Pré-Operacional`, `Em Liquidação` ou `Cancelado`. Um fundo encerrado
              aparece como `Cancelado`.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/list",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "etf_category": etf_category,
                        "limit": limit,
                        "page": page,
                        "search": search,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "status": status,
                        "symbols": symbols,
                    },
                    fund_list_params.FundListParams,
                ),
            ),
            cast_to=FundListResponse,
        )

    async def dividends(
        self,
        *,
        asset_type: Literal["etf", "fiagro", "fiinfra", "fif", "fidc", "fip", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        end_date: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        sort_by: Literal["lastDatePrior", "paymentDate", "declaredDate", "symbol", "rate"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        start_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundDividendsResponse:
        """
        Dividendos e rendimentos de ETFs, FIAGRO, FI-Infra, FIF, FIDC e FIP listados.
        Cada evento traz data de declaração, data-com (`lastDatePrior`), data ex quando
        existe, data de pagamento, valor por cota e rótulo.

        Use para calcular renda, montar calendários de pagamento e comparar rendimentos.

        Os filtros `startDate` e `endDate` usam `paymentDate`. Sem `symbols` e `cnpjs`,
        a resposta traz todos os fundos.

        FIIs ficam em [dividendos de FIIs](https://brapi.dev/docs/fiis/dividendos). Um
        ticker de FII neste endpoint retorna erro 400.

        O histórico começa no primeiro evento verificável de cada fundo. Não há data
        inicial única. As fontes são documentos da CVM e comunicados de administradores
        e gestores. Eventos de tickers antigos continuam depois de um renome. A brapi
        não estima datas de pagamento. A revisão é mensal.

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          end_date: Data final no formato YYYY-MM-DD.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          sort_by: Campo usado na ordenação.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`).

          start_date: Data inicial no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/dividends",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "end_date": end_date,
                        "limit": limit,
                        "page": page,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "start_date": start_date,
                        "symbols": symbols,
                    },
                    fund_dividends_params.FundDividendsParams,
                ),
            ),
            cast_to=FundDividendsResponse,
        )

    async def exposure(
        self,
        *,
        positions: str,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundExposureResponse:
        """
        A exposição final de uma carteira de ativos: cada item abre até os ativos
        finais, e o resultado junta tudo por empresa, país, setor e classe de ativo.

        Use para saber quanto uma carteira tem, no total, em uma empresa (NVIDIA pelo
        WRLD11, pelo IVVB11 e pelo NVDC34), em um país ou em um setor.

        Informe `positions` com até 200 itens: tickers de ações, units, BDRs, ETFs, BDRs
        de ETF, ou CNPJs de fundos, cada um com o valor em reais (`PETR4:3000`) ou o
        peso (`PETR4:30%`).

        Como cada item abre:

        - Fundo ou ETF brasileiro: pela carteira mensal do fundo, abrindo os fundos que
          ele tem, como em `/api/v2/funds/holdings`.
        - BDR de ETF: pela carteira do ETF no exterior, dos relatórios públicos dos
          fundos. BDRs de ouro, prata e criptoativos viram o próprio ativo.
        - Ação, unit ou BDR de empresa: a própria empresa. Uma ação direta soma com a
          mesma empresa dentro dos fundos.

        `companies` junta as classes de ações de uma empresa e os BDRs dela, quando a
        ligação é conhecida. `paths` mostra quanto vem de cada item, até 10 itens;
        `pathsCount` conta todos. `totals` e `assetClasses` fecham 100%.

        `coverage.unresolved` lista as 50 maiores partes que não abrem (fundos sem
        carteira, posições confidenciais, fundos pequenos demais para abrir), com o
        motivo e o peso; `coverage.otherUnresolved` soma o resto. Os fundos de todos os
        itens dividem um limite de posições: os de maior peso na carteira abrem
        primeiro. As carteiras têm datas diferentes: `coverage.oldestReferenceDate` traz
        a mais antiga.

        Plano Pro.

        Args:
          positions: Itens separados por vírgula, até 200: ticker ou CNPJ, com o valor em reais
              (`WRLD11:10000`) ou o peso (`WRLD11:30%`). Sem valor, o item recebe a média dos
              outros; sem nenhum valor, todos têm o mesmo peso. Use ponto como separador
              decimal.

          limit: Empresas por página. Padrão 50, máximo 500.

          page: Página, a partir de 1.

          reference_date: Data no formato YYYY-MM-DD. Traz o mês mais recente até esta data. Sem ela, traz
              o mês mais recente.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/exposure",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "positions": positions,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                    },
                    fund_exposure_params.FundExposureParams,
                ),
            ),
            cast_to=FundExposureResponse,
        )

    async def holders(
        self,
        *,
        asset_class: str | Omit = omit,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpj: str | Omit = omit,
        include: str | Omit = omit,
        issuer: Literal["true", "false"] | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        scope: Literal["direct", "indirect", "all"] | Omit = omit,
        sort_by: Literal["marketValue", "weightPercent", "bought", "sold"] | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        symbol: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundHoldersResponse:
        """
        Fundos que têm um ativo em carteira, com o valor e o peso da posição em cada
        fundo. Os dados vêm da carteira mensal que os fundos entregam à CVM.

        Use para ver quais fundos e ETFs compram uma ação, quais têm ações ou dívida de
        uma empresa, ou quais fundos têm cotas de outro fundo.

        Informe `symbol` (ticker na bolsa, como `PETR4`) ou `cnpj`. O CNPJ de um fundo
        traz quem tem cotas dele. O CNPJ de uma empresa traz quem tem as ações dela
        (todos os tickers, como `PETR3` e `PETR4`), as debêntures e os outros títulos de
        dívida que ela emitiu. Com `issuer=true`, um ticker de ação faz o mesmo que o
        CNPJ da empresa. `asset.type` diz como o ativo foi lido e `asset.symbols` lista
        os tickers buscados.

        Cada fundo aparece uma vez, com os valores somados. `positions` mostra cada
        ativo da posição. Use `assetClass=equity` para ver só as ações.

        Por padrão (`scope=direct`), só posições diretas: um fundo que tem o ativo por
        meio de outro fundo não aparece. Ações próprias e emprestadas somam uma posição.
        Derivativos, valores a pagar e posições confidenciais não aparecem.

        Fundos que têm o ativo por meio de outros fundos: use `scope=indirect` (só
        esses) ou `scope=all` (os dois). O caminho passa por fundos de fundos, ETFs,
        BDRs de ETF e os fundos do exterior por trás deles. Assim, um fundo que tem
        WRLD11 aparece entre os que têm NVIDIA (NVDC34). Um BDR de empresa também busca
        a ação no exterior: as ações da NVIDIA que os fundos têm fora do país e dentro
        dos fundos do exterior.

        Com `scope=indirect` ou `all`:

        - `marketValue` e `weightPercent` trazem a exposição total do fundo ao ativo,
          direta mais indireta. `directValue` e `directWeightPercent` trazem só a
          posição direta, e `indirectValue` a parte por meio de outros fundos.
        - `paths` traz os 3 caminhos de maior valor, cada um com os fundos no caminho
          (`via`), o peso e o valor. A posição direta é o caminho com `via` vazio.
        - A mesma posição aparece em cada fundo acima dela, então a soma dos fundos
          conta a posição mais de uma vez. `summary.totalValue` conta cada posição uma
          vez. `summary` traz também quantos fundos têm o ativo só direto, só indireto
          ou dos dois jeitos.
        - `change`, `sortBy=bought`, `sortBy=sold` e `include=movers` continuam sobre a
          posição direta. `include=direct` traz também `topDirect`: as maiores posições
          diretas, na mesma resposta. O valor indireto muda quando um fundo no meio do
          caminho negocia, e isso não é compra nem venda do fundo.
          `previousIndirectValue` traz o valor indireto do mês anterior.
        - Um fundo só abre outro a partir de 0,01% do patrimônio e até 5 níveis.
          Posições confidenciais nunca abrem. Os fundos do exterior publicam a carteira
          a cada trimestre: `summary.oldestReferenceDate` traz a data mais antiga usada.

        Sem `referenceDate`, a resposta traz o mês mais recente que a maioria dos fundos
        já entregou: os fundos entregam a carteira ao longo de semanas.

        Quem comprou e quem vendeu: `change` compara cada fundo com o mês anterior com
        carteiras (`previousReferenceDate`). `change.changeValue` estima o valor
        comprado ou vendido pela diferença de quantidade vezes o preço do mês, então a
        alta ou a queda do preço não conta. A quantidade do mês anterior é ajustada por
        desdobramentos, grupamentos e bonificações. Use `sortBy=bought` para os maiores
        compradores e `sortBy=sold` para os maiores vendedores, inclusive os que zeraram
        a posição. Com `include=movers`, a mesma resposta traz também `topBuyers` e
        `topSellers`. `summary` traz quantos fundos compraram e venderam e o saldo do
        mês. Uma linha com quantidade e valor zerados conta como posição zerada.

        Um fundo que ainda não entregou a carteira do mês não conta como venda. Um fundo
        sem carteira no mês anterior, ou com posições confidenciais da mesma classe do
        ativo em um dos dois meses, fica com `change.status` `unknown` e não entra nos
        totais. Quando um evento muda a quantidade de ações sem fator conhecido (como
        incorporação ou redução de capital), `change` e os totais vêm `null`.

        `return12mPercent` traz a variação do valor da cota de cada fundo nos 12 meses
        até `referenceDate`, sem os rendimentos distribuídos.

        Plano Pro.

        Args:
          asset_class: Só posições destas classes de ativo, separadas por vírgula. Ex.: `equity` para
              só ações de uma empresa.

          asset_type: Só fundos deste tipo. Ex.: `etf`.

          cnpj: CNPJ de um fundo, para ver quais fundos têm cotas dele, ou de uma empresa, para
              ver quais fundos têm ações ou dívida dela. Use `symbol` ou `cnpj`, não os dois.

          include: Listas extras na mesma resposta, separadas por vírgula, até `limit` de cada.
              `movers` traz `topBuyers` e `topSellers`: os maiores compradores e vendedores do
              mês. `direct`, com `scope=indirect` ou `all`, traz `topDirect`: as maiores
              posições diretas.

          issuer: `true` troca o ticker de `symbol` por todos os ativos da empresa: ações, units,
              debêntures e outros títulos de dívida. Padrão `false`.

          limit: Fundos por página. Padrão 20, máximo 100.

          page: Página, a partir de 1.

          reference_date: Data no formato YYYY-MM-DD. Traz o mês mais recente até esta data. Sem ela, traz
              o mês mais recente que a maioria dos fundos já entregou.

          scope:
              `direct` (padrão): fundos que têm o ativo na própria carteira. `indirect`:
              fundos que têm o ativo por meio de outros fundos (fundos de fundos, ETFs, BDRs
              de ETF e os fundos do exterior por trás deles). `all`: os dois. Com `indirect` e
              `all`, `marketValue` e `weightPercent` trazem a exposição total do fundo, e cada
              fundo traz `directValue`, `indirectValue` e `paths`.

          sort_by: `marketValue` (padrão) ou `weightPercent` listam os fundos que têm o ativo.
              `bought` lista só os fundos que compraram no mês, pelo valor comprado
              (`change.changeValue`). `sold` lista só os que venderam, inclusive os que
              zeraram a posição, pelo valor vendido.

          sort_order: Ordem crescente (`asc`) ou decrescente (`desc`, padrão). Com `bought` e `sold`,
              `desc` traz primeiro as maiores compras ou vendas.

          symbol: Ticker do ativo na bolsa. Ex.: PETR4.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/holders",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "asset_class": asset_class,
                        "asset_type": asset_type,
                        "cnpj": cnpj,
                        "include": include,
                        "issuer": issuer,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                        "scope": scope,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "symbol": symbol,
                    },
                    fund_holders_params.FundHoldersParams,
                ),
            ),
            cast_to=FundHoldersResponse,
        )

    async def indicators(
        self,
        *,
        asset_type: Literal["fii", "fiagro", "fiinfra", "fif", "fidc", "fip", "etf", "other"] | Omit = omit,
        cnpjs: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundIndicatorsResponse:
        """
        Indicadores mais recentes de um ou mais fundos: preço de mercado, valor
        patrimonial por cota (`navPerShare`), a razão entre os dois, patrimônio, ativos
        e número de cotistas.

        Use para comparar preço e valor patrimonial, medir ágio ou deságio e ver o
        tamanho do fundo.

        `priceDate` é a data do último fechamento. `asOfDate` é a data do informe com a
        cota e o patrimônio, que costuma chegar dias depois do pregão.

        Um fundo com subclasses tem uma cota para cada uma. Use `subclasses`, que traz o
        código da CVM, o nome e a última cota de cada subclasse. Nesses fundos,
        `navPerShare` fica na última cota única, com a data em `asOfDate`, ou vem
        `null`.

        Informe `symbols` ou `cnpjs`. Se você não tem o identificador, use a
        [lista de fundos](https://brapi.dev/docs/fundos/listagem).

        Plano Pro.

        Args:
          asset_type: Tipo do fundo.

          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/indicators",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "asset_type": asset_type,
                        "cnpjs": cnpjs,
                        "symbols": symbols,
                    },
                    fund_indicators_params.FundIndicatorsParams,
                ),
            ),
            cast_to=FundIndicatorsResponse,
        )

    async def portfolio(
        self,
        *,
        cnpjs: str | Omit = omit,
        include: str | Omit = omit,
        limit: int | Omit = omit,
        page: int | Omit = omit,
        reference_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundPortfolioResponse:
        """Carteira de fundos FI e FIF, do arquivo CDA da CVM.

        As posições vêm agrupadas em
        títulos públicos, cotas de fundos, crédito privado, ativos listados, recebíveis
        e valores a pagar.

        Use para ver onde o fundo investe e qual o peso de cada grupo de ativos.

        Informe `symbols` ou `cnpjs`. Sem `referenceDate`, a resposta traz a carteira
        mais recente.

        Filtre os grupos com `include`: `publicBonds`, `fundHoldings`, `creditAssets`,
        `listedSecurities`, `receivables` e `payables`.

        Posições confidenciais aparecem só no total, em `confidentialSummary`.

        A CVM publica o CDA com meses de atraso. Mostre `referenceDate` junto do dado.

        Plano Pro.

        Args:
          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          include: Grupos de ativos separados por vírgula. Ex.: publicBonds,creditAssets.

          limit: Itens por página.

          page: Número da página, a partir de 1.

          reference_date: Mês de referência no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/portfolio",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cnpjs": cnpjs,
                        "include": include,
                        "limit": limit,
                        "page": page,
                        "reference_date": reference_date,
                        "symbols": symbols,
                    },
                    fund_portfolio_params.FundPortfolioParams,
                ),
            ),
            cast_to=FundPortfolioResponse,
        )

    async def profile(
        self,
        *,
        cnpjs: str | Omit = omit,
        end_date: str | Omit = omit,
        include: str | Omit = omit,
        reference_date: str | Omit = omit,
        start_date: str | Omit = omit,
        symbols: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundProfileResponse:
        """
        Perfil mensal de fundos FI e FIF, conforme a CVM: distribuição de cotistas,
        medidas de risco, liquidez, concentração e exposição a crédito privado.

        Use para ver se o fundo é de varejo ou institucional e quanto do patrimônio está
        em ativos de baixa liquidez.

        Informe `symbols` ou `cnpjs`. Sem filtro de data, a resposta traz o perfil mais
        recente de cada fundo.

        Plano Pro.

        Args:
          cnpjs: CNPJs separados por vírgula, até 20, com ou sem pontuação.

          end_date: Data final no formato YYYY-MM-DD.

          reference_date: Mês de referência no formato YYYY-MM-DD.

          start_date: Data inicial no formato YYYY-MM-DD.

          symbols: Tickers separados por vírgula, até 20. Ex.: JURO11,XPCA11.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/profile",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cnpjs": cnpjs,
                        "end_date": end_date,
                        "include": include,
                        "reference_date": reference_date,
                        "start_date": start_date,
                        "symbols": symbols,
                    },
                    fund_profile_params.FundProfileParams,
                ),
            ),
            cast_to=FundProfileResponse,
        )

    async def screener(
        self,
        *,
        anbima_classification: str | Omit = omit,
        asset_type: Literal["fii", "fiagro", "fiinfra", "etf", "fidc", "fip", "fif", "unlisted"] | Omit = omit,
        average_daily_traded_value_max: float | Omit = omit,
        average_daily_traded_value_min: float | Omit = omit,
        change_percent_max: float | Omit = omit,
        change_percent_min: float | Omit = omit,
        classification: Literal["renda-fixa", "multimercado", "acoes", "cambial", "fmp-fgts"] | Omit = omit,
        dividend_yield_max: float | Omit = omit,
        dividend_yield_min: float | Omit = omit,
        equity_max: float | Omit = omit,
        equity_min: float | Omit = omit,
        etf_category: Literal["fixed-income", "equity", "crypto", "real-estate"] | Omit = omit,
        income_months12m_max: float | Omit = omit,
        income_months12m_min: float | Omit = omit,
        last_dividend_max: float | Omit = omit,
        last_dividend_min: float | Omit = omit,
        last_dividend_yield_max: float | Omit = omit,
        last_dividend_yield_min: float | Omit = omit,
        last_price_max: float | Omit = omit,
        last_price_min: float | Omit = omit,
        limit: int | Omit = omit,
        manager: str | Omit = omit,
        market_cap_max: float | Omit = omit,
        market_cap_min: float | Omit = omit,
        nav_per_share_max: float | Omit = omit,
        nav_per_share_min: float | Omit = omit,
        net_flow1m_max: float | Omit = omit,
        net_flow1m_min: float | Omit = omit,
        page: int | Omit = omit,
        price_change12m_max: float | Omit = omit,
        price_change12m_min: float | Omit = omit,
        price_to_nav_max: float | Omit = omit,
        price_to_nav_min: float | Omit = omit,
        return12m_max: float | Omit = omit,
        return12m_min: float | Omit = omit,
        return1m_max: float | Omit = omit,
        return1m_min: float | Omit = omit,
        return36m_max: float | Omit = omit,
        return36m_min: float | Omit = omit,
        return_day_max: float | Omit = omit,
        return_day_min: float | Omit = omit,
        return_ytd_max: float | Omit = omit,
        return_ytd_min: float | Omit = omit,
        search: str | Omit = omit,
        segment: str | Omit = omit,
        segment_type: Literal["tijolo", "papel", "hibrido", "fof"] | Omit = omit,
        sort_by: Literal[
            "symbol",
            "name",
            "lastPrice",
            "changePercent",
            "volume",
            "averageDailyTradedValue",
            "marketCap",
            "dividendYield",
            "lastDividend",
            "lastDividendYield",
            "incomeMonths12m",
            "navPerShare",
            "priceToNav",
            "equity",
            "totalInvestors",
            "priceChange12m",
            "totalFeePercent",
            "cnpj",
            "returnDay",
            "return1m",
            "returnYtd",
            "return12m",
            "return36m",
            "netFlow1m",
        ]
        | Omit = omit,
        sort_order: Literal["asc", "desc"] | Omit = omit,
        total_fee_percent_max: float | Omit = omit,
        total_fee_percent_min: float | Omit = omit,
        total_investors_max: float | Omit = omit,
        total_investors_min: float | Omit = omit,
        volume_max: float | Omit = omit,
        volume_min: float | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FundScreenerResponse:
        """Filtra e ordena os fundos de investimento por indicadores.

        Uma chamada percorre
        todos os fundos.

        Sem `assetType`, ou com um tipo listado, a busca cobre os fundos negociados na
        B3 (FIIs, Fiagros, FI-Infra, ETFs, FIDCs e FIPs), por preço, rendimentos, P/VP,
        liquidez, patrimônio e cotistas. Para FIIs, `segmentType` separa tijolo, papel,
        fundos de fundos e híbridos, e `segment` usa o segmento do cadastro da CVM. Para
        ETFs, `etfCategory` separa renda fixa, renda variável, cripto e imobiliário.

        Com `assetType=unlisted`, a busca cobre os fundos sem ticker na B3,
        identificados pelo CNPJ (renda fixa, multimercado, ações, previdência), por
        rentabilidade, patrimônio, cotistas e captação. Entram os fundos com situação
        "Em Funcionamento Normal" na CVM que enviaram o informe diário nos últimos 20
        dias. `classification` usa a classe da CVM, `anbimaClassification` busca parte
        da classificação ANBIMA e `manager` busca parte do nome do gestor. Cada item
        traz `cnpj` em vez de `symbol`.

        Um filtro ou uma ordenação de um só grupo de fundos responde 400 no outro grupo.

        Cada indicador aceita `{chave}Min` e `{chave}Max`. Os limites são inclusivos e
        usam a mesma unidade da resposta: 10% é `0.1`. Um filtro remove os fundos sem o
        dado. Na ordenação, os nulos ficam no fim.

        Exemplos:

        - FIIs de papel com dividend yield de pelo menos 12% e P/VP até 0,95:
          `?assetType=fii&segmentType=papel&dividendYieldMin=0.12&priceToNavMax=0.95&sortBy=dividendYield`
        - ETFs de renda fixa pela menor taxa:
          `?assetType=etf&etfCategory=fixed-income&sortBy=totalFeePercent&sortOrder=asc`
        - Fundos de previdência de renda fixa pela maior rentabilidade em 12 meses:
          `?assetType=unlisted&classification=renda-fixa&anbimaClassification=Previdência&sortBy=return12m`
        - Fundos cujo CNPJ começa com 12.345.678:
          `?assetType=unlisted&search=12.345.678`

        `dividendYield` soma só os rendimentos dos últimos 12 meses pela data-com, sem
        amortizações, e divide pelo último preço. `priceToNav` usa o último preço e o
        valor patrimonial por cota do último informe. `averageDailyTradedValue` divide o
        valor negociado nos últimos 30 dias pelos pregões do período.

        Os dados dos fundos sem ticker vêm do informe diário que os fundos enviam à CVM.
        Ele costuma chegar com 1 a 3 dias úteis de atraso: `navDate` mostra a data do
        último informe de cada fundo. As rentabilidades são a variação da cota: brutas
        de imposto de renda e líquidas de taxas. Uma rentabilidade é nula quando falta a
        cota inicial ou quando a cota muda mais de 10 vezes no período, o que indica
        desdobramento ou grupamento de cotas.

        Plano Pro.

        Indicadores dos fundos listados:

        | Indicador                  | Chave                     | Unidade                    |
        | -------------------------- | ------------------------- | -------------------------- |
        | Preço                      | `lastPrice`               | reais                      |
        | Variação no dia            | `changePercent`           | porcentagem (2.81 = 2,81%) |
        | Volume                     | `volume`                  | quantidade                 |
        | Liquidez diária            | `averageDailyTradedValue` | reais                      |
        | Valor de mercado           | `marketCap`               | reais                      |
        | Dividend yield 12m         | `dividendYield`           | fração (0.06 = 6%)         |
        | Último rendimento          | `lastDividend`            | reais                      |
        | Yield do último rendimento | `lastDividendYield`       | fração (0.06 = 6%)         |
        | Meses com rendimento       | `incomeMonths12m`         | quantidade                 |
        | Valor patrimonial/cota     | `navPerShare`             | reais                      |
        | P/VP                       | `priceToNav`              | múltiplo                   |
        | Patrimônio líquido         | `equity`                  | reais                      |
        | Cotistas                   | `totalInvestors`          | quantidade                 |
        | Variação em 12 meses       | `priceChange12m`          | fração (0.06 = 6%)         |
        | Taxa total                 | `totalFeePercent`         | porcentagem (2.81 = 2,81%) |

        Indicadores dos fundos sem ticker (`assetType=unlisted`):

        | Indicador                 | Chave            | Unidade            |
        | ------------------------- | ---------------- | ------------------ |
        | Valor da cota             | `navPerShare`    | reais              |
        | Variação no dia           | `returnDay`      | fração (0.06 = 6%) |
        | Rentabilidade em 1 mês    | `return1m`       | fração (0.06 = 6%) |
        | Rentabilidade no ano      | `returnYtd`      | fração (0.06 = 6%) |
        | Rentabilidade em 12 meses | `return12m`      | fração (0.06 = 6%) |
        | Rentabilidade em 36 meses | `return36m`      | fração (0.06 = 6%) |
        | Patrimônio líquido        | `equity`         | reais              |
        | Cotistas                  | `totalInvestors` | quantidade         |
        | Captação líquida em 1 mês | `netFlow1m`      | reais              |

        Args:
          anbima_classification:
              Parte da classificação ANBIMA, sem diferença de maiúsculas e acentos. Exemplos:
              Previdência, Exterior, Crédito Livre. Só com `assetType=unlisted`.

          asset_type: Tipo do fundo listado: fii, fiagro, fiinfra, etf, fidc, fip ou fif. Sem ele,
              todos os fundos listados. `unlisted` troca para os fundos sem ticker na bolsa,
              por CNPJ.

          average_daily_traded_value_max: Liquidez diária: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          average_daily_traded_value_min: Liquidez diária: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          change_percent_max: Variação no dia: valor máximo, inclusive. Unidade: porcentagem (2.81 = 2,81%).
              Só para fundos listados.

          change_percent_min: Variação no dia: valor mínimo, inclusive. Unidade: porcentagem (2.81 = 2,81%).
              Só para fundos listados.

          classification: Classe do fundo na CVM: renda-fixa, multimercado, acoes, cambial ou fmp-fgts. Só
              com `assetType=unlisted`.

          dividend_yield_max: Dividend yield 12m: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          dividend_yield_min: Dividend yield 12m: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          equity_max: Patrimônio líquido: valor máximo, inclusive. Unidade: reais.

          equity_min: Patrimônio líquido: valor mínimo, inclusive. Unidade: reais.

          etf_category: Categoria do ETF pela lista da bolsa: fixed-income, equity, crypto ou
              real-estate. Só para fundos listados.

          income_months12m_max: Meses com rendimento: valor máximo, inclusive. Unidade: quantidade. Só para
              fundos listados.

          income_months12m_min: Meses com rendimento: valor mínimo, inclusive. Unidade: quantidade. Só para
              fundos listados.

          last_dividend_max: Último rendimento: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          last_dividend_min: Último rendimento: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          last_dividend_yield_max: Yield do último rendimento: valor máximo, inclusive. Unidade: fração (0.06 =
              6%). Só para fundos listados.

          last_dividend_yield_min: Yield do último rendimento: valor mínimo, inclusive. Unidade: fração (0.06 =
              6%). Só para fundos listados.

          last_price_max: Preço: valor máximo, inclusive. Unidade: reais. Só para fundos listados.

          last_price_min: Preço: valor mínimo, inclusive. Unidade: reais. Só para fundos listados.

          limit: Itens por página. Máximo: 200.

          manager: Parte do nome do gestor, sem diferença de maiúsculas e acentos. Só com
              `assetType=unlisted`.

          market_cap_max: Valor de mercado: valor máximo, inclusive. Unidade: reais. Só para fundos
              listados.

          market_cap_min: Valor de mercado: valor mínimo, inclusive. Unidade: reais. Só para fundos
              listados.

          nav_per_share_max: Valor patrimonial/cota: valor máximo, inclusive. Unidade: reais.

          nav_per_share_min: Valor patrimonial/cota: valor mínimo, inclusive. Unidade: reais.

          net_flow1m_max: Captação líquida em 1 mês: valor máximo, inclusive. Unidade: reais. Só com
              `assetType=unlisted`.

          net_flow1m_min: Captação líquida em 1 mês: valor mínimo, inclusive. Unidade: reais. Só com
              `assetType=unlisted`.

          page: Número da página. Começa em 1.

          price_change12m_max: Variação em 12 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          price_change12m_min: Variação em 12 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              para fundos listados.

          price_to_nav_max: P/VP: valor máximo, inclusive. Unidade: múltiplo. Só para fundos listados.

          price_to_nav_min: P/VP: valor mínimo, inclusive. Unidade: múltiplo. Só para fundos listados.

          return12m_max: Rentabilidade em 12 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return12m_min: Rentabilidade em 12 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return1m_max: Rentabilidade em 1 mês: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return1m_min: Rentabilidade em 1 mês: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return36m_max: Rentabilidade em 36 meses: valor máximo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return36m_min: Rentabilidade em 36 meses: valor mínimo, inclusive. Unidade: fração (0.06 = 6%).
              Só com `assetType=unlisted`.

          return_day_max: Variação no dia: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só com
              `assetType=unlisted`.

          return_day_min: Variação no dia: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só com
              `assetType=unlisted`.

          return_ytd_max: Rentabilidade no ano: valor máximo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          return_ytd_min: Rentabilidade no ano: valor mínimo, inclusive. Unidade: fração (0.06 = 6%). Só
              com `assetType=unlisted`.

          search: Parte do ticker ou do nome do fundo. Com `assetType=unlisted`, palavras do nome
              ou da razão social, em qualquer ordem e sem exigir termos como FIC, FIA ou
              "Fundo de Investimento"; números, com ou sem pontuação, buscam o início do CNPJ.

          segment: Segmento do FII no cadastro da CVM, como Logística, Shoppings, Escritórios ou
              Títulos e Val. Mob. Nome exato, sem diferença de maiúsculas. Só para fundos
              listados.

          segment_type: Tipo do FII pelo último informe: tijolo (imóveis), papel (CRI, LCI e títulos),
              fof (cotas de outros FIIs) ou hibrido. Só para fundos listados.

          sort_by: Campo de ordenação: uma chave de métrica, `symbol` ou `name`; com
              `assetType=unlisted`, uma chave de indicador, `name` ou `cnpj`. Padrão:
              `averageDailyTradedValue`; com `assetType=unlisted`, `totalInvestors`. Valores
              nulos ficam no fim.

          sort_order: Ordem. Padrão: `desc`.

          total_fee_percent_max: Taxa total: valor máximo, inclusive. Unidade: porcentagem (2.81 = 2,81%). Só
              para fundos listados.

          total_fee_percent_min: Taxa total: valor mínimo, inclusive. Unidade: porcentagem (2.81 = 2,81%). Só
              para fundos listados.

          total_investors_max: Cotistas: valor máximo, inclusive. Unidade: quantidade.

          total_investors_min: Cotistas: valor mínimo, inclusive. Unidade: quantidade.

          volume_max: Volume: valor máximo, inclusive. Unidade: quantidade. Só para fundos listados.

          volume_min: Volume: valor mínimo, inclusive. Unidade: quantidade. Só para fundos listados.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/v2/funds/screener",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "anbima_classification": anbima_classification,
                        "asset_type": asset_type,
                        "average_daily_traded_value_max": average_daily_traded_value_max,
                        "average_daily_traded_value_min": average_daily_traded_value_min,
                        "change_percent_max": change_percent_max,
                        "change_percent_min": change_percent_min,
                        "classification": classification,
                        "dividend_yield_max": dividend_yield_max,
                        "dividend_yield_min": dividend_yield_min,
                        "equity_max": equity_max,
                        "equity_min": equity_min,
                        "etf_category": etf_category,
                        "income_months12m_max": income_months12m_max,
                        "income_months12m_min": income_months12m_min,
                        "last_dividend_max": last_dividend_max,
                        "last_dividend_min": last_dividend_min,
                        "last_dividend_yield_max": last_dividend_yield_max,
                        "last_dividend_yield_min": last_dividend_yield_min,
                        "last_price_max": last_price_max,
                        "last_price_min": last_price_min,
                        "limit": limit,
                        "manager": manager,
                        "market_cap_max": market_cap_max,
                        "market_cap_min": market_cap_min,
                        "nav_per_share_max": nav_per_share_max,
                        "nav_per_share_min": nav_per_share_min,
                        "net_flow1m_max": net_flow1m_max,
                        "net_flow1m_min": net_flow1m_min,
                        "page": page,
                        "price_change12m_max": price_change12m_max,
                        "price_change12m_min": price_change12m_min,
                        "price_to_nav_max": price_to_nav_max,
                        "price_to_nav_min": price_to_nav_min,
                        "return12m_max": return12m_max,
                        "return12m_min": return12m_min,
                        "return1m_max": return1m_max,
                        "return1m_min": return1m_min,
                        "return36m_max": return36m_max,
                        "return36m_min": return36m_min,
                        "return_day_max": return_day_max,
                        "return_day_min": return_day_min,
                        "return_ytd_max": return_ytd_max,
                        "return_ytd_min": return_ytd_min,
                        "search": search,
                        "segment": segment,
                        "segment_type": segment_type,
                        "sort_by": sort_by,
                        "sort_order": sort_order,
                        "total_fee_percent_max": total_fee_percent_max,
                        "total_fee_percent_min": total_fee_percent_min,
                        "total_investors_max": total_investors_max,
                        "total_investors_min": total_investors_min,
                        "volume_max": volume_max,
                        "volume_min": volume_min,
                    },
                    fund_screener_params.FundScreenerParams,
                ),
            ),
            cast_to=FundScreenerResponse,
        )


class FundsResourceWithRawResponse:
    def __init__(self, funds: FundsResource) -> None:
        self._funds = funds

        self.list = to_raw_response_wrapper(
            funds.list,
        )
        self.dividends = to_raw_response_wrapper(
            funds.dividends,
        )
        self.exposure = to_raw_response_wrapper(
            funds.exposure,
        )
        self.holders = to_raw_response_wrapper(
            funds.holders,
        )
        self.indicators = to_raw_response_wrapper(
            funds.indicators,
        )
        self.portfolio = to_raw_response_wrapper(
            funds.portfolio,
        )
        self.profile = to_raw_response_wrapper(
            funds.profile,
        )
        self.screener = to_raw_response_wrapper(
            funds.screener,
        )

    @cached_property
    def nav(self) -> NavResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return NavResourceWithRawResponse(self._funds.nav)

    @cached_property
    def holdings(self) -> HoldingsResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return HoldingsResourceWithRawResponse(self._funds.holdings)

    @cached_property
    def crowding(self) -> CrowdingResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return CrowdingResourceWithRawResponse(self._funds.crowding)

    @cached_property
    def fiagro(self) -> FiagroResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FiagroResourceWithRawResponse(self._funds.fiagro)

    @cached_property
    def fidc(self) -> FidcResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FidcResourceWithRawResponse(self._funds.fidc)

    @cached_property
    def fip(self) -> FipResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FipResourceWithRawResponse(self._funds.fip)


class AsyncFundsResourceWithRawResponse:
    def __init__(self, funds: AsyncFundsResource) -> None:
        self._funds = funds

        self.list = async_to_raw_response_wrapper(
            funds.list,
        )
        self.dividends = async_to_raw_response_wrapper(
            funds.dividends,
        )
        self.exposure = async_to_raw_response_wrapper(
            funds.exposure,
        )
        self.holders = async_to_raw_response_wrapper(
            funds.holders,
        )
        self.indicators = async_to_raw_response_wrapper(
            funds.indicators,
        )
        self.portfolio = async_to_raw_response_wrapper(
            funds.portfolio,
        )
        self.profile = async_to_raw_response_wrapper(
            funds.profile,
        )
        self.screener = async_to_raw_response_wrapper(
            funds.screener,
        )

    @cached_property
    def nav(self) -> AsyncNavResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncNavResourceWithRawResponse(self._funds.nav)

    @cached_property
    def holdings(self) -> AsyncHoldingsResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncHoldingsResourceWithRawResponse(self._funds.holdings)

    @cached_property
    def crowding(self) -> AsyncCrowdingResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncCrowdingResourceWithRawResponse(self._funds.crowding)

    @cached_property
    def fiagro(self) -> AsyncFiagroResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFiagroResourceWithRawResponse(self._funds.fiagro)

    @cached_property
    def fidc(self) -> AsyncFidcResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFidcResourceWithRawResponse(self._funds.fidc)

    @cached_property
    def fip(self) -> AsyncFipResourceWithRawResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFipResourceWithRawResponse(self._funds.fip)


class FundsResourceWithStreamingResponse:
    def __init__(self, funds: FundsResource) -> None:
        self._funds = funds

        self.list = to_streamed_response_wrapper(
            funds.list,
        )
        self.dividends = to_streamed_response_wrapper(
            funds.dividends,
        )
        self.exposure = to_streamed_response_wrapper(
            funds.exposure,
        )
        self.holders = to_streamed_response_wrapper(
            funds.holders,
        )
        self.indicators = to_streamed_response_wrapper(
            funds.indicators,
        )
        self.portfolio = to_streamed_response_wrapper(
            funds.portfolio,
        )
        self.profile = to_streamed_response_wrapper(
            funds.profile,
        )
        self.screener = to_streamed_response_wrapper(
            funds.screener,
        )

    @cached_property
    def nav(self) -> NavResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return NavResourceWithStreamingResponse(self._funds.nav)

    @cached_property
    def holdings(self) -> HoldingsResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return HoldingsResourceWithStreamingResponse(self._funds.holdings)

    @cached_property
    def crowding(self) -> CrowdingResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return CrowdingResourceWithStreamingResponse(self._funds.crowding)

    @cached_property
    def fiagro(self) -> FiagroResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FiagroResourceWithStreamingResponse(self._funds.fiagro)

    @cached_property
    def fidc(self) -> FidcResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FidcResourceWithStreamingResponse(self._funds.fidc)

    @cached_property
    def fip(self) -> FipResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return FipResourceWithStreamingResponse(self._funds.fip)


class AsyncFundsResourceWithStreamingResponse:
    def __init__(self, funds: AsyncFundsResource) -> None:
        self._funds = funds

        self.list = async_to_streamed_response_wrapper(
            funds.list,
        )
        self.dividends = async_to_streamed_response_wrapper(
            funds.dividends,
        )
        self.exposure = async_to_streamed_response_wrapper(
            funds.exposure,
        )
        self.holders = async_to_streamed_response_wrapper(
            funds.holders,
        )
        self.indicators = async_to_streamed_response_wrapper(
            funds.indicators,
        )
        self.portfolio = async_to_streamed_response_wrapper(
            funds.portfolio,
        )
        self.profile = async_to_streamed_response_wrapper(
            funds.profile,
        )
        self.screener = async_to_streamed_response_wrapper(
            funds.screener,
        )

    @cached_property
    def nav(self) -> AsyncNavResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncNavResourceWithStreamingResponse(self._funds.nav)

    @cached_property
    def holdings(self) -> AsyncHoldingsResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncHoldingsResourceWithStreamingResponse(self._funds.holdings)

    @cached_property
    def crowding(self) -> AsyncCrowdingResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncCrowdingResourceWithStreamingResponse(self._funds.crowding)

    @cached_property
    def fiagro(self) -> AsyncFiagroResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFiagroResourceWithStreamingResponse(self._funds.fiagro)

    @cached_property
    def fidc(self) -> AsyncFidcResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFidcResourceWithStreamingResponse(self._funds.fidc)

    @cached_property
    def fip(self) -> AsyncFipResourceWithStreamingResponse:
        """
        Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
        """
        return AsyncFipResourceWithStreamingResponse(self._funds.fip)

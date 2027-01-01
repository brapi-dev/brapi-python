# Changelog

## [1.16.0](https://github.com/brapi-dev/brapi-python/compare/v1.15.1...v1.16.0) (2027-01-01)


### Features

* **api:** add ROIC and EV/EBIT computed from stored indicators ([6f378e4](https://github.com/brapi-dev/brapi-python/commit/6f378e4dc8c06ea17d40dedfc20b96df18e68a14))
* **api:** add the Basel ratios of banks to financial data ([e2bd0e2](https://github.com/brapi-dev/brapi-python/commit/e2bd0e22c10c1ccc788b18c3d4bba7e103738b6b))
* **api:** add the end date of the 12-month financial data ([40e7044](https://github.com/brapi-dev/brapi-python/commit/40e70449047d9f345ee02bf7d6b54e5e8ab11360))
* **api:** B3 trading calendar, market status and technical indicators ([a3bd500](https://github.com/brapi-dev/brapi-python/commit/a3bd5006356c86f4bdbec5bd241539d261360e18))
* **api:** classify the companies behind BDRs by sector ([3a06180](https://github.com/brapi-dev/brapi-python/commit/3a0618057f9261196b5065e98637c4cc5e0128ef))
* **api:** filter news by update time ([71da97f](https://github.com/brapi-dev/brapi-python/commit/71da97f83a00717c384b9fa2a19ba6a34fd103fa))
* **api:** filter statements by consolidation basis ([99153f6](https://github.com/brapi-dev/brapi-python/commit/99153f6f77c94d0af55439a6c20657ca232b0b4c))
* **api:** give the conversion ratio of pure ticker changes ([1365f99](https://github.com/brapi-dev/brapi-python/commit/1365f9991a500183fa4e43982d589153a34ea826))
* **api:** list the IRDM11 and RBRF11 fund mergers in ticker renames ([3ca6f2a](https://github.com/brapi-dev/brapi-python/commit/3ca6f2abab0b482c082cbe4cf018dd7a00152f94))
* **api:** one-time Pro trial requests for free accounts ([254ab2c](https://github.com/brapi-dev/brapi-python/commit/254ab2cc495f73a883fc6734a4e169ce678233ec))
* **api:** return the B3 sector classification ([ab41db3](https://github.com/brapi-dev/brapi-python/commit/ab41db3e66fc0cb9f9b4a03dcb76fec4b77b6c56))
* **api:** return the BDR ratio as a number ([1540d1e](https://github.com/brapi-dev/brapi-python/commit/1540d1ef2779c8b68553442ddacd8e74add5f730))
* **api:** return the ISIN in the ticker list and find tickers by ISIN ([ed6ccd0](https://github.com/brapi-dev/brapi-python/commit/ed6ccd009a6754dee9ae19e3329fb0cce00ec26a))
* **api:** search funds without accents and show the NAV date in the list ([6882431](https://github.com/brapi-dev/brapi-python/commit/68824317e688503582e04daa743b2c264ee7537f))
* **api:** tell if a BDR is of shares, a REIT or an ETF ([1dfd0ee](https://github.com/brapi-dev/brapi-python/commit/1dfd0eeb04f4a4555dca101ef563afd35ad98f91))
* **api:** tell why a ticker is unknown in the resolve endpoint ([3ff6e01](https://github.com/brapi-dev/brapi-python/commit/3ff6e0157daa50fbe8b2f73538a2b00d4cc03716))
* **bulk:** full-history files for yearly Pro and Business ([f0ee7d7](https://github.com/brapi-dev/brapi-python/commit/f0ee7d78fc189ff187950ee019f8900aa3eb8299))
* **bulk:** list the full-history file endpoints in the API spec ([3caf5f0](https://github.com/brapi-dev/brapi-python/commit/3caf5f02c480e4e9816df9176d77cb3138595785))
* **cash-flow:** CAPEX from CVM investing line names ([b579c26](https://github.com/brapi-dev/brapi-python/commit/b579c2667c5a14e3ff7761bef9caa345aae44dfd))
* **dividends:** return B3 subscription rights in dividends subscriptions ([8685378](https://github.com/brapi-dev/brapi-python/commit/86853780921e2ab0fee4f32c87761948d7b53cc3))
* **indexes:** IFIX and B3 index daily history from B3 ([f9daba2](https://github.com/brapi-dev/brapi-python/commit/f9daba27546144068ae6e814c256e5488bc4c204))
* offer the full files in Parquet ([9dd83bb](https://github.com/brapi-dev/brapi-python/commit/9dd83bbc5341b01390307902626a86905ad74142))
* open derivatives of every listed company, from the notes of the annual statements ([7110038](https://github.com/brapi-dev/brapi-python/commit/711003883f74817c2c49a4bfb4c9f010fa3c0876))
* **plans:** put the Business plan on sale ([312bc66](https://github.com/brapi-dev/brapi-python/commit/312bc667ad9c4358ea367df15489224217453d82))
* store and return the daily NAV of each fund subclass ([a4e5191](https://github.com/brapi-dev/brapi-python/commit/a4e5191794a7325729ad09131c1f58ac35b02752))


### Bug Fixes

* **api:** add the missing fields to the related news example ([1159524](https://github.com/brapi-dev/brapi-python/commit/11595244fa7b02185e162788693c190512a3820f))
* **api:** fill the equity split for industrial balance sheets ([d177264](https://github.com/brapi-dev/brapi-python/commit/d1772640e923800bbb1eb52799258001232a4c52))
* **api:** give no fund vacancy when an impossible building area decides it ([405502a](https://github.com/brapi-dev/brapi-python/commit/405502a321a1bad7106422bb019ed14c646584db))
* **api:** report price history for delisted tickers in coverage ([c8c2b87](https://github.com/brapi-dev/brapi-python/commit/c8c2b875f0b603d0da89f028483028dfc18ccf99))
* **api:** return null for a FII vacancy that the same report contradicts ([c02345c](https://github.com/brapi-dev/brapi-python/commit/c02345c52049ef2f1b021d06e167535c0e14615b))
* **api:** say that total debt already includes debentures and leases ([cd52155](https://github.com/brapi-dev/brapi-python/commit/cd521559966212d9385ad9980ab65b366e5e8d71))
* **api:** say what cleanEbit and cleanEbitda hold ([eaed713](https://github.com/brapi-dev/brapi-python/commit/eaed7132ae840d695941d8f9929855602ea07b47))
* **api:** tell a stock without payouts from an unknown ticker ([101699c](https://github.com/brapi-dev/brapi-python/commit/101699c56001f7e291c1253492cacccb6476e3a3))
* **etl:** drop supplier and loan splits filed as zero under a total ([2f9d071](https://github.com/brapi-dev/brapi-python/commit/2f9d0716c267ec1cf591df01c7056874c735fcb2))
* **etl:** set the status of closed funds from the CVM fund registry ([e17e0f2](https://github.com/brapi-dev/brapi-python/commit/e17e0f2d8cb9b17c79521119e70ae0c22f3dc537))
* type subscription warrants as warrant, not stock ([5b4fe64](https://github.com/brapi-dev/brapi-python/commit/5b4fe64be600a378489a664f7e55ddb48235b744))


### Chores

* **package:** add PyPI keywords ([#27](https://github.com/brapi-dev/brapi-python/issues/27)) ([5d320df](https://github.com/brapi-dev/brapi-python/commit/5d320dfd50f8b0b33c233e85d6d2d60c0b4ead20))


### Documentation

* **api:** define the FII dividend yield fields ([fa80e3d](https://github.com/brapi-dev/brapi-python/commit/fa80e3d48aa2f651f733dea2a40585f5b7788dad))
* **api:** explain the price and yield rules of stock statistics ([3db16b4](https://github.com/brapi-dev/brapi-python/commit/3db16b4b6f11f80f326a26da6063295439582a0a))
* **api:** point FII dividends docs to the quote route for splits and subscriptions ([c85cd56](https://github.com/brapi-dev/brapi-python/commit/c85cd56f2b5cde3ceb3fae6fa12beb2c35cd5302))
* **api:** replace expired option examples with contracts that return data ([0edec6b](https://github.com/brapi-dev/brapi-python/commit/0edec6b1c63983e403cdd1b50382148fc1baa013))
* **api:** say that dividends subscriptions is always empty ([1c28a6d](https://github.com/brapi-dev/brapi-python/commit/1c28a6dbe48a419f2271724b2b4202bcc48dd667))
* **api:** say that revenue-sources lookThrough covers ETFs ([f7c920e](https://github.com/brapi-dev/brapi-python/commit/f7c920e787da27f2364ecf02b462f6ef14d5c35e))
* **api:** say when the PTAX stops and that updatedAtDate is UTC ([f49465a](https://github.com/brapi-dev/brapi-python/commit/f49465a4d17d2fe6cb35d2df60fcdef36425a2e1))
* **api:** state where an intraday series starts and what its bars hold ([ff2d088](https://github.com/brapi-dev/brapi-python/commit/ff2d088b9d9a0784aa772bbc65bc1899fb61f7eb))

## [1.15.1](https://github.com/brapi-dev/brapi-python/compare/v1.15.0...v1.15.1) (2026-11-26)


### Documentation

* **funds:** point /funds/crowding to the monthly history route ([f2021bc](https://github.com/brapi-dev/brapi-python/commit/f2021bcf1daa08acff1d5352e363f12af042a11c))

## [1.15.0](https://github.com/brapi-dev/brapi-python/compare/v1.14.0...v1.15.0) (2026-11-25)


### Features

* **funds:** investors section on the ticker page — holders, buyers, sellers, insider trades ([31fbd21](https://github.com/brapi-dev/brapi-python/commit/31fbd21f00ba5093223428275a4d5562942adcff))
* **quotes:** find funds without a ticker by name in the carteira fields ([3af7256](https://github.com/brapi-dev/brapi-python/commit/3af7256399b8a492f0ee959a70476cad55064361))
* **web:** own pages for the two market maps ([0fa04f4](https://github.com/brapi-dev/brapi-python/commit/0fa04f4ba3c71bdd65fc306999f7fbb629dcbebc))

## [1.14.0](https://github.com/brapi-dev/brapi-python/compare/v1.13.0...v1.14.0) (2026-11-13)


### Features

* **funds:** fund and ETF holdings with look-through, holders and index composition ([7fba550](https://github.com/brapi-dev/brapi-python/commit/7fba550b74565e05921a3f88deb152b4bf89c484))
* **funds:** holdings history, company holders lookup, SEC backfill, quote page section ([a9f8a19](https://github.com/brapi-dev/brapi-python/commit/a9f8a199dc54c7550963a48fb62bce514f4717b9))
* **funds:** portfolio composition from fund manager pages ([d3b1a1c](https://github.com/brapi-dev/brapi-python/commit/d3b1a1cb96d88f4fdf3d6f1747edac6d1af1fa69))


### Bug Fixes

* **web:** show the 30-day usage window without a renewal date ([3dfaa67](https://github.com/brapi-dev/brapi-python/commit/3dfaa678e7e65782312ebb12d93ddabd272cb92e))

## [1.13.0](https://github.com/brapi-dev/brapi-python/compare/v1.12.0...v1.13.0) (2026-11-07)


### Features

* add a Fundos tab to /quotes for funds without a ticker, by CNPJ ([2953e97](https://github.com/brapi-dev/brapi-python/commit/2953e9768b2d7cc5545f822cd27bb507048b4009))
* **api:** add a fund screener endpoint ([3482372](https://github.com/brapi-dev/brapi-python/commit/34823729514dabbc072834e82163c198de86ec00))
* **api:** debenture codes, CNPJ and cnpjs filter in the earnings calendar ([8e3d6ee](https://github.com/brapi-dev/brapi-python/commit/8e3d6ee42b6743f71e14b4ac15943ffec509243d))
* **api:** debentures list and profile endpoints ([35aaae6](https://github.com/brapi-dev/brapi-python/commit/35aaae6e79b4d258a7f989876b513cae0de62e1a))
* **api:** earnings calendar for B3 companies ([5a68c42](https://github.com/brapi-dev/brapi-python/commit/5a68c4212900c960ec9602533ba021d54d879bac))
* **api:** merge the CNPJ fund screener into /funds/screener?assetType=unlisted ([64e9b3f](https://github.com/brapi-dev/brapi-python/commit/64e9b3f9321804b4256911a6a2e77fdc3538ab73))
* **api:** show the B3 listing segment in the company profile ([c7d1618](https://github.com/brapi-dev/brapi-python/commit/c7d1618350635922cbc1c9153aa50eedf975425a))
* **api:** show the consolidation basis of each statement period ([d01b8fe](https://github.com/brapi-dev/brapi-python/commit/d01b8feda852b162ba96d1d564d33dd643d2dbbc))
* **etl:** ETF balance sheets and income statements from FNET balancetes ([af8a018](https://github.com/brapi-dev/brapi-python/commit/af8a018a3cfc41ab5fe8ea87c93d2a216aa9ac21))
* **etl:** read BDR payouts from CVM RAD ([4ffd1c3](https://github.com/brapi-dev/brapi-python/commit/4ffd1c37684abb3910a3c70c3cd33f682a226c40))
* **etl:** read the segment table again with the net revenue total ([9151e66](https://github.com/brapi-dev/brapi-python/commit/9151e66860be84e8c39733f014921178fda62270))
* **etl:** split DVA third-party remuneration into interest, rents, and other ([2d2d277](https://github.com/brapi-dev/brapi-python/commit/2d2d2779f273d6ed7607f88430110fb328c2e572))
* **etl:** valuation indicators for BDRs with SEC statements ([ab2d24f](https://github.com/brapi-dev/brapi-python/commit/ab2d24f26e163668ec664653b197ad7c88eef3fc))
* **funds:** FIAGRO coverage endpoints and more monthly report fields ([ca32439](https://github.com/brapi-dev/brapi-python/commit/ca32439c3501d67c524236838af3c2d257c03180))
* **news:** market and company news with AI summaries and articles ([fc58fcd](https://github.com/brapi-dev/brapi-python/commit/fc58fcd056fd5f3a0d032d7053e29a3443c10477))
* revenue sources by activity for companies, BDRs, FIIs, funds, and ETFs ([68de1f2](https://github.com/brapi-dev/brapi-python/commit/68de1f291b621396809215cefba49b945cafea35))
* **revenue-sources:** a review model ends label disputes when it keeps the first-pass labels ([b53d79c](https://github.com/brapi-dev/brapi-python/commit/b53d79c277ad3fb93424f9cb6b10581fe0bf404f))
* **revenue-sources:** quarterly revenue by segment from CVM ITR filings ([021a9bc](https://github.com/brapi-dev/brapi-python/commit/021a9bc5b8e68f59f2d5a70caff1895fb6e7d4df))
* **web:** debenture pages, the Debêntures tab and debentures in search ([2ab8cd1](https://github.com/brapi-dev/brapi-python/commit/2ab8cd1d5e9d38918eb6ccb2520e3bf9aae9e220))


### Bug Fixes

* **api:** accept the etf asset type in fund dividends ([06acdf4](https://github.com/brapi-dev/brapi-python/commit/06acdf403c91c9152fd867b8dee1efe94d0e1c4c))
* **api:** compute fund priceToNav with the close of the NAV day ([0f87954](https://github.com/brapi-dev/brapi-python/commit/0f879544d675c56bbdf86489189efdd3ef626592))
* **api:** date the fund price by its own close ([7af5351](https://github.com/brapi-dev/brapi-python/commit/7af535146006a126701d2b68801359ad47148b31))
* **api:** keep the 3-month revenue of a renamed segment ([d3101ab](https://github.com/brapi-dev/brapi-python/commit/d3101abfd1fba020fad4fc6c4e2b69ebe3adfa32))
* **api:** point ETF and fund coverage to the fund endpoints ([1ce1f34](https://github.com/brapi-dev/brapi-python/commit/1ce1f34631461ec7ea4e878be092fbaf9cb4c909))
* **api:** read FII monthly reports in fund indicators and list ([5de59c3](https://github.com/brapi-dev/brapi-python/commit/5de59c35c0e1ec936b39a6d83873d3bc4c9d5346))
* **chat:** tell the AI chat that listingSegment NM is Novo Mercado ([3b16308](https://github.com/brapi-dev/brapi-python/commit/3b16308a781e452366a679efc2a4746c503534de))
* **earnings-calendar:** keep past estimates scheduled, keep last tickers ([518e0ca](https://github.com/brapi-dev/brapi-python/commit/518e0ca1cc18f10c00d549e5b52f6fdd1b78733a))
* **etl:** put payouts on the split-adjusted price basis ([639e1b4](https://github.com/brapi-dev/brapi-python/commit/639e1b47d6c2fa133985b006eb007a6e2a8325a8))
* **funds:** tell fixed-income ETFs from equity ETFs ([258a915](https://github.com/brapi-dev/brapi-python/commit/258a915d0a4caa23d447bd217ea914f92394fb95))
* **revenue-sources:** read each quarter with the segments of the period before ([981098e](https://github.com/brapi-dev/brapi-python/commit/981098e0bfe84887e763197ac2f61bdff2907dee))


### Documentation

* **api:** mark the history open as nullable ([75bcb50](https://github.com/brapi-dev/brapi-python/commit/75bcb504f26a5400e59a50b3c5a24585a369fb0c))
* **api:** state the real referenceDate of the FII indicator history ([120be95](https://github.com/brapi-dev/brapi-python/commit/120be95c6649c747f6f1fc5455d4880e6e8b0fc5))

## [1.12.0](https://github.com/brapi-dev/brapi-python/compare/v1.11.1...v1.12.0) (2026-10-23)


### Features

* add ETF fees from fund regulations ([1fbfb09](https://github.com/brapi-dev/brapi-python/commit/1fbfb09094719a225d4f81730654326a39b7f4fe))


### Bug Fixes

* **api:** date no-trade snapshots by session and keep the endDate session ([d07f9c4](https://github.com/brapi-dev/brapi-python/commit/d07f9c43a317c08e7488f52990d2d23251ad1a43))
* support-reported data, billing and sign-in bugs ([e8b1595](https://github.com/brapi-dev/brapi-python/commit/e8b15951883949cc9f7fca35bba7ec4695cd6d86))

## [1.11.1](https://github.com/brapi-dev/brapi-python/compare/v1.11.0...v1.11.1) (2026-10-13)


### Bug Fixes

* **fii:** include announced future payments in /fii/dividends ([1a657f4](https://github.com/brapi-dev/brapi-python/commit/1a657f477571e3b744e4d340cfcfb30172dd2697))

## [1.11.0](https://github.com/brapi-dev/brapi-python/compare/v1.10.0...v1.11.0) (2026-10-07)


### Features

* **crypto:** persist daily history for available coins ([eef46f5](https://github.com/brapi-dev/brapi-python/commit/eef46f592f1343a7830263f92fb02d0f898b0205))
* **web:** market analysis workspace for /quotes and /quote/[ticker], with AI actions ([c454ed1](https://github.com/brapi-dev/brapi-python/commit/c454ed1a91068ad4ef1e49114c26d98d3e8f6af3))


### Bug Fixes

* **api:** preserve original ticker histories ([4ab9b9e](https://github.com/brapi-dev/brapi-python/commit/4ab9b9e908b0cb0b5943310306b63dc756775ce8))


### Documentation

* **api:** use Portuguese words for series codes and cross pairs ([0eb6529](https://github.com/brapi-dev/brapi-python/commit/0eb6529acffdb4c48a750e980eb10da6e8f52682))

## [1.10.0](https://github.com/brapi-dev/brapi-python/compare/v1.9.1...v1.10.0) (2026-10-02)


### Features

* **api:** publish insider transactions in API, pricing, chat, and MCP ([5054a85](https://github.com/brapi-dev/brapi-python/commit/5054a85b0955b3e89f698d4e67b6b98e45d770ba))

## [1.9.1](https://github.com/brapi-dev/brapi-python/compare/v1.9.0...v1.9.1) (2026-10-01)


### Bug Fixes

* **api:** reject unavailable crypto quotes and clarify response docs ([3cfb7ec](https://github.com/brapi-dev/brapi-python/commit/3cfb7ec27a4b89d2c5bd462adc9392919d12c38e))
* **api:** resolve AXIA share conversions without merging history ([67fb212](https://github.com/brapi-dev/brapi-python/commit/67fb2127fda03ef726faf138fe8a89514246353f))
* **api:** use historical exchange rates for crypto prices ([3bfee28](https://github.com/brapi-dev/brapi-python/commit/3bfee28abcf02e374fc640432c6116283c457c18))

## [1.9.0](https://github.com/brapi-dev/brapi-python/compare/v1.8.0...v1.9.0) (2026-09-29)


### Features

* **sdk:** generate the TypeScript and Python SDKs with stlc ([625a82e](https://github.com/brapi-dev/brapi-python/commit/625a82e5cd8716215453319f38bfe746be78d50f))


### Bug Fixes

* **ci:** publish to PyPI with trusted publishing ([c995db3](https://github.com/brapi-dev/brapi-python/commit/c995db3acb1ff767ac66ce8d1247f99e3986b46f))
* **ci:** publish to PyPI with trusted publishing ([11178c3](https://github.com/brapi-dev/brapi-python/commit/11178c38965fb1c2d05645ad1cd26cae10c614c5))

## [1.8.0](https://github.com/brapi-dev/brapi-python/compare/v1.7.0...v1.8.0) (2026-09-29)


### Features

* full API coverage and auth fix ([83e1eab](https://github.com/brapi-dev/brapi-python/commit/83e1eabe30c4ac65ebd7818de7a5911b229aa3e2))

## 1.7.0 (2026-09-23)

Full Changelog: [v1.6.0...v1.7.0](https://github.com/brapi-dev/brapi-python/compare/v1.6.0...v1.7.0)

### Features

* **api:** api update ([9fa5b4f](https://github.com/brapi-dev/brapi-python/commit/9fa5b4f26db024b1c6f1dd6b764bb5469caaec75))
* **api:** api update ([090d70a](https://github.com/brapi-dev/brapi-python/commit/090d70a04e883c17035118e6272b1a3a67aac4b2))
* **api:** api update ([846d1cc](https://github.com/brapi-dev/brapi-python/commit/846d1cc7b3963e8253ba9aa0f534c7c0c5a15854))
* **api:** api update ([fd52eeb](https://github.com/brapi-dev/brapi-python/commit/fd52eebdf6030812a49dbd949418146de3b9eee9))
* **api:** api update ([4ad61a5](https://github.com/brapi-dev/brapi-python/commit/4ad61a5d636f09dc6ec038adcef069a61f6ccc59))
* **api:** api update ([bc65837](https://github.com/brapi-dev/brapi-python/commit/bc658373787b240ee985a587901aa8d9ad2532a3))
* **api:** api update ([4d2bc0a](https://github.com/brapi-dev/brapi-python/commit/4d2bc0aab3ce83a2ee54198df763edac1c338470))
* **api:** api update ([ea7470f](https://github.com/brapi-dev/brapi-python/commit/ea7470f791b60a043840d9ea5c7cc5e64832baa3))
* **api:** api update ([26541f2](https://github.com/brapi-dev/brapi-python/commit/26541f26d59fb1c56c09d3eb229dc3aaba57edc1))
* **api:** api update ([bb284b5](https://github.com/brapi-dev/brapi-python/commit/bb284b566f4543033d89fd10055457d7a6d7bd70))
* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([7e697d6](https://github.com/brapi-dev/brapi-python/commit/7e697d6099b1e28a9babeb18df7f81749d7f23f8))

## 1.6.0 (2026-07-10)

Full Changelog: [v1.5.0...v1.6.0](https://github.com/brapi-dev/brapi-python/compare/v1.5.0...v1.6.0)

### Features

* **api:** api update ([d4af396](https://github.com/brapi-dev/brapi-python/commit/d4af396ab6df3bc4745c6c77157f7447f93b4cc6))

## 1.5.0 (2026-06-23)

Full Changelog: [v1.4.0...v1.5.0](https://github.com/brapi-dev/brapi-python/compare/v1.4.0...v1.5.0)

### Features

* **api:** api update ([76040e7](https://github.com/brapi-dev/brapi-python/commit/76040e7b591282a62171ab8b8fb09861792789fb))

## 1.4.0 (2026-05-28)

Full Changelog: [v1.3.0...v1.4.0](https://github.com/brapi-dev/brapi-python/compare/v1.3.0...v1.4.0)

### Features

* **api:** api update ([d293ad8](https://github.com/brapi-dev/brapi-python/commit/d293ad8b00f5d1e51c1dfa92fd4c41d56660b90a))
* **api:** api update ([7fcaaff](https://github.com/brapi-dev/brapi-python/commit/7fcaaff76a52c2a337f63ffe20c68cde5d2ee661))

## 1.3.0 (2026-05-14)

Full Changelog: [v1.2.0...v1.3.0](https://github.com/brapi-dev/brapi-python/compare/v1.2.0...v1.3.0)

### Features

* **api:** api update ([d14ac86](https://github.com/brapi-dev/brapi-python/commit/d14ac86534b391d76741c66288b6de13587b04c8))
* **api:** api update ([e5b6f83](https://github.com/brapi-dev/brapi-python/commit/e5b6f83dfaa8e56f3ee5f8d3cbb63f20ef134d75))
* **api:** api update ([3cd15f0](https://github.com/brapi-dev/brapi-python/commit/3cd15f03d4ef87c43d54a307b5de78cb1668d5fd))


### Chores

* format all `api.md` files ([691c9c6](https://github.com/brapi-dev/brapi-python/commit/691c9c699beb5779f2593de827024d861963eb73))
* **internal:** add request options to SSE classes ([c83d52b](https://github.com/brapi-dev/brapi-python/commit/c83d52b1acbd6d9f062aa08aea4633d2ff465ab3))
* **internal:** bump dependencies ([2afb698](https://github.com/brapi-dev/brapi-python/commit/2afb69816a7f44ee93344c61f94eb86f4c340e9f))
* **internal:** codegen related update ([9d762c1](https://github.com/brapi-dev/brapi-python/commit/9d762c157eedd219a2b2b3759071ac25b8d369a2))
* **internal:** codegen related update ([12bc0a4](https://github.com/brapi-dev/brapi-python/commit/12bc0a45ac8548a0088485b390d2b62b5c5d4067))
* **internal:** codegen related update ([9e205f4](https://github.com/brapi-dev/brapi-python/commit/9e205f4d519846a0df06ff9692614ddb8db7cd68))
* **internal:** codegen related update ([1cd1130](https://github.com/brapi-dev/brapi-python/commit/1cd11301a9c48f7e87080f3c0fed1b7ffe65d24e))
* **internal:** codegen related update ([ca33256](https://github.com/brapi-dev/brapi-python/commit/ca33256ebbce63bc4d1704fed00dfec12fcaee3e))
* **internal:** codegen related update ([c544f50](https://github.com/brapi-dev/brapi-python/commit/c544f50c8fd0ffe00e9736da46380290f355ead6))
* **internal:** codegen related update ([6692c9b](https://github.com/brapi-dev/brapi-python/commit/6692c9b20d96d03d072e1db6b56bbcdfe1d852a5))
* **internal:** codegen related update ([b344fe8](https://github.com/brapi-dev/brapi-python/commit/b344fe8ef180aa53bcba7cae0ab1736031f79941))
* **internal:** codegen related update ([c48bfd7](https://github.com/brapi-dev/brapi-python/commit/c48bfd77ef22184d9befd319f68a4653e68f03b2))
* **internal:** fix lint error on Python 3.14 ([8f891ca](https://github.com/brapi-dev/brapi-python/commit/8f891ca4cd532ff0b5bc2ea4748868189d1ac5bf))
* **internal:** make `test_proxy_environment_variables` more resilient ([a298056](https://github.com/brapi-dev/brapi-python/commit/a298056128baf138f8493c80d34ecc8d67af02fa))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([a2e60c5](https://github.com/brapi-dev/brapi-python/commit/a2e60c5bb3762cf3de9e7bb7d54a3e6b91a77fb4))
* **internal:** remove mock server code ([02c10f5](https://github.com/brapi-dev/brapi-python/commit/02c10f56762ea1456bc03934ebddd6c6f78fef81))
* update mock server docs ([4b7594f](https://github.com/brapi-dev/brapi-python/commit/4b7594fc083f530ddddeaa052a641efaccaf8d6b))

## 1.2.0 (2026-01-30)

Full Changelog: [v1.1.0...v1.2.0](https://github.com/brapi-dev/brapi-python/compare/v1.1.0...v1.2.0)

### Features

* **client:** add custom JSON encoder for extended type support ([05834cc](https://github.com/brapi-dev/brapi-python/commit/05834ccc9e905ba5a730eacf03080b93d6acede9))


### Chores

* **ci:** upgrade `actions/github-script` ([c133c8f](https://github.com/brapi-dev/brapi-python/commit/c133c8fa5a7baffae64a019c1fe7825033320509))
* **internal:** update `actions/checkout` version ([3cafae4](https://github.com/brapi-dev/brapi-python/commit/3cafae4bb3e4f151d053cb677159303489836eb9))

## 1.1.0 (2026-01-14)

Full Changelog: [v1.0.5...v1.1.0](https://github.com/brapi-dev/brapi-python/compare/v1.0.5...v1.1.0)

### Features

* **client:** add support for binary request streaming ([f7eb87e](https://github.com/brapi-dev/brapi-python/commit/f7eb87e9fc953d88d4089f62da193dac2348f940))


### Chores

* **internal:** codegen related update ([320cbf8](https://github.com/brapi-dev/brapi-python/commit/320cbf88b64040419879dd30e0afd4e349ddbd16))

## 1.0.5 (2025-12-19)

Full Changelog: [v1.0.4...v1.0.5](https://github.com/brapi-dev/brapi-python/compare/v1.0.4...v1.0.5)

### Bug Fixes

* use async_to_httpx_files in patch method ([a061229](https://github.com/brapi-dev/brapi-python/commit/a0612291f12c3dbc71faab50d3beb93848801db3))


### Chores

* **internal:** add `--fix` argument to lint script ([76c6f31](https://github.com/brapi-dev/brapi-python/commit/76c6f31884a3fc3588c955002aba49679fd42e9b))
* **internal:** add missing files argument to base client ([cababd6](https://github.com/brapi-dev/brapi-python/commit/cababd656bcc34c68419a4d00812965f92e0fa5c))
* speedup initial import ([7261e02](https://github.com/brapi-dev/brapi-python/commit/7261e025f7cf5448c964892296d7c54999926cdd))

## 1.0.4 (2025-12-09)

Full Changelog: [v1.0.3...v1.0.4](https://github.com/brapi-dev/brapi-python/compare/v1.0.3...v1.0.4)

### Bug Fixes

* ensure streams are always closed ([d1f3a3e](https://github.com/brapi-dev/brapi-python/commit/d1f3a3e1d98fb1ed84e31a58a1df5332446cd793))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([d1f1fcc](https://github.com/brapi-dev/brapi-python/commit/d1f1fcc15a0457f8c03ed22ed76730bee6b56fc1))


### Chores

* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([c03a35a](https://github.com/brapi-dev/brapi-python/commit/c03a35aa19cb32632f2929ebe8e44c171445e5fd))
* **docs:** use environment variables for authentication in code snippets ([f80ab62](https://github.com/brapi-dev/brapi-python/commit/f80ab628737e2f32db10fc63b47ad0339733c57f))
* update lockfile ([972cee4](https://github.com/brapi-dev/brapi-python/commit/972cee46353bc8dd7a096f975ae233e508bcf6ec))

## 1.0.3 (2025-11-22)

Full Changelog: [v1.0.2...v1.0.3](https://github.com/brapi-dev/brapi-python/compare/v1.0.2...v1.0.3)

### Chores

* add Python 3.14 classifier and testing ([bb6876e](https://github.com/brapi-dev/brapi-python/commit/bb6876e969d28e9458d89cc54c134c43261397e6))

## 1.0.2 (2025-11-12)

Full Changelog: [v1.0.1...v1.0.2](https://github.com/brapi-dev/brapi-python/compare/v1.0.1...v1.0.2)

### Bug Fixes

* **client:** close streams without requiring full consumption ([a23e5a4](https://github.com/brapi-dev/brapi-python/commit/a23e5a4c2d30869c11ab6e09f3eea4ee847c68c4))
* compat with Python 3.14 ([7d86ba1](https://github.com/brapi-dev/brapi-python/commit/7d86ba177c65bde5e0e84c2b7dea7e0f1667cce5))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([220d879](https://github.com/brapi-dev/brapi-python/commit/220d879c5e6ed1762b5815b007e5dcc942a2e0e4))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([d11f1ff](https://github.com/brapi-dev/brapi-python/commit/d11f1ffe7fe451a81c01c4cc90054f6e4190e2de))
* **internal:** grammar fix (it's -&gt; its) ([1d324d4](https://github.com/brapi-dev/brapi-python/commit/1d324d4f8e18fde597d35938226fd2ca7efda9d1))
* **package:** drop Python 3.8 support ([0d274f6](https://github.com/brapi-dev/brapi-python/commit/0d274f6b323c4005e8e5ad10fac72c3aca27e3b8))

## 1.0.1 (2025-10-18)

Full Changelog: [v1.0.0...v1.0.1](https://github.com/brapi-dev/brapi-python/compare/v1.0.0...v1.0.1)

### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([58fd5fc](https://github.com/brapi-dev/brapi-python/commit/58fd5fc95c4b0b4e3f92fc5bca2d6dcea5bbe8c9))

## 1.0.0 (2025-10-12)

Full Changelog: [v0.0.1...v1.0.0](https://github.com/brapi-dev/brapi-python/compare/v0.0.1...v1.0.0)

### Chores

* sync repo ([a54d73b](https://github.com/brapi-dev/brapi-python/commit/a54d73b6e3d9e6f0347ff61d73885cf6cadb4c56))
* update SDK settings ([5313c1b](https://github.com/brapi-dev/brapi-python/commit/5313c1bccd7d4366b768ec14fa6a22cb0ebbefd0))
* update SDK settings ([604a534](https://github.com/brapi-dev/brapi-python/commit/604a534b7fc3daf6e9128a98e74aca9295a02c70))
* update SDK settings ([551afe3](https://github.com/brapi-dev/brapi-python/commit/551afe39d139c11f6e6ace580ed8faa06217a073))
* update SDK settings ([14efeb5](https://github.com/brapi-dev/brapi-python/commit/14efeb558642ad68760ce354f10d6f37a1df7f68))

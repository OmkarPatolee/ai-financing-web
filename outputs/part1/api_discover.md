# RiskModels Python SDK (0.3.11)

## Auth
- Static API key: RISKMODELS_API_KEY → Bearer token (no refresh).
- API key only: set RISKMODELS_API_KEY (rm_agent_* or rm_user_*). There is no client_credentials grant.
- Default OAuth scope string: `ticker-returns risk-decomposition batch-analysis factor-correlation macro-factor-series rankings`

## Costs (ballpark)
- **metrics_per_request_usd**: ~0.005
- **ticker_returns_per_request_usd**: ~0.005
- **batch_analyze_per_position_usd**: ~0.002 (min ~0.01/call)
- **note**: See X-API-Cost-USD header and OpenAPI descriptions; cached responses may be free.

## Limits
{
  "batch_tickers_max": 100,
  "returns_years_max": 15,
  "batch_years_max": 15
}

## Tool definition hints
For each entry in methods[], build a tool: use name (or an alias) as tool name, description as the tool description, and map parameters[] to JSON Schema properties (required[] from parameters where required=true). Returns describes the SDK return type for docstrings.

## Methods (canonical + aliases + parameters)
### `decompose` (aliases: decompose_position)
Calls POST /decompose and returns the simplified four-layer ERM3 exposure with tradable hedge ETFs. Sign convention: hedge[etf] == exposure[layer].hr, the ETF dollar position per $1 long (negative = short). Same billing as get_metrics ($0.005).
  Scopes: ticker-returns (OAuth)
  Parameters:
  - `ticker` (string, required): US equity symbol; alias-resolved.
  - `as_dataframe` (boolean, optional, default=False): If True, return one row per layer with SDK attrs.
  Returns: **dict | pandas.DataFrame** — JSON body (default) or 4-row frame: layer, er, hr, hedge_etf.

### `get_metrics` (aliases: get_risk)
Fetch the latest ERM3 risk metrics for one ticker. Returns semantic column names (e.g. l3_market_hr). Prefer as_dataframe=True so the frame includes attrs (legend, cheatsheet).
  Scopes: ticker-returns (OAuth)
  Parameters:
  - `ticker` (string, required): US equity symbol; may be alias-resolved (e.g. GOOGL→GOOG).
  - `as_dataframe` (boolean, optional, default=False): If True, return a one-row pandas.DataFrame with SDK attrs.
  - `validate` (string, optional, enum=['off', 'warn', 'error']): Override client default for ER sum / HR sign checks.
  Returns: **pandas.DataFrame | dict** — Semantic metrics row; dict path omits DataFrame attrs. Includes V3 keys l1_*/l2_*/l3_* (HR, ER, betas, CFR, FR, RR) and the Lstar-dispatched companion pair lstar_rr (residual return at the level Lstar picked) + lstar_level (1=L1, 2=L2, 3=L3, null=no rec) at the canonical 1% marginal-ER threshold. For a different threshold use get_lstar(threshold=...). See OpenAPI MetricsV3 for the full field list.

### `get_metrics_with_macro_correlation` (aliases: —)
Calls get_metrics(as_dataframe=True) then get_factor_correlation_single(as_dataframe=True); concatenates columns and merges lineage. Use for post-close / agent snapshots. macro_corr_* are return correlations, not hedge notionals (see COMBINED_ERM3_MACRO_LEGEND).
  Scopes: ticker-returns (OAuth), factor-correlation
  Parameters:
  - `ticker` (string, required): US equity symbol.
  - `factors` (array, optional): Macro keys; default all six.
  - `return_type` (string, optional, default='l3_residual', enum=['gross', 'l1', 'l2', 'l3_residual']): Stock return series for correlation vs macro (gross vs ERM3 residuals).
  - `window_days` (integer, optional, default=252): Trailing paired-day window for correlation (20–2000).
  - `method` (string, optional, default='pearson', enum=['pearson', 'spearman']): Correlation estimator.
  - `validate` (string, optional, enum=['off', 'warn', 'error']): Passed through to get_metrics.
  Returns: **pandas.DataFrame** — Single row: ERM3 fields + macro_corr_* + macro_* parameter columns.

### `get_ticker_returns` (aliases: get_history, get_returns_series)
Time series of gross returns and rolling L3 hedge ratio / explained-risk columns with semantic names (l3_market_hr, …).
  Scopes: ticker-returns
  Parameters:
  - `ticker` (string, required): Symbol.
  - `years` (integer, optional, default=1): History length (1–15).
  - `limit` (integer, optional): Optional max rows.
  - `format` (string, optional, default='json', enum=['json', 'parquet', 'csv']): Response format.
  - `nocache` (boolean, optional): Bypass cache when supported.
  - `validate` (string, optional, enum=['off', 'warn', 'error']): Validation mode for last row.
  Returns: **pandas.DataFrame** — Daily rows with SDK attrs.

### `get_returns` (aliases: —)
Forwards to get_ticker_returns (which now supports both stocks and ETFs). Emits DeprecationWarning.
  Scopes: ticker-returns
  Parameters:
  - `ticker` (string, required): Symbol.
  - `years` (integer, optional, default=1): History length.
  - `format` (string, optional, default='json', enum=['json', 'parquet', 'csv']): json/parquet/csv.
  Returns: **pandas.DataFrame** — Same shape as get_ticker_returns.

### `get_etf_returns` (aliases: —)
Forwards to get_ticker_returns. ETF returns are now served from ds_etf.zarr via /ticker-returns; L1/L2/L3 columns are null for ETFs.
  Scopes: ticker-returns
  Parameters:
  - `symbol` (string, required): ETF ticker (e.g. SPY).
  - `years` (integer, optional, default=1): History length.
  - `format` (string, optional, default='json', enum=['json', 'parquet', 'csv']): json/parquet/csv.
  Returns: **pandas.DataFrame** — Same shape as get_ticker_returns.

### `get_plaid_holdings` (aliases: —)
Returns holdings, accounts, securities, and summary for the authenticated user. Requires API key scope plaid:holdings when scopes are set. Use with link-token + exchange-public-token in the web app to connect accounts first.
  Scopes: plaid-holdings, plaid:holdings
  Parameters:
  - `authorization` (http_header, required): Bearer token; API keys with explicit scopes need plaid:holdings (or *).
  Returns: **dict** — holdings, accounts, securities, summary, _metadata, _agent.

### `post_portfolio_risk_index` (aliases: —)
Weighted portfolio ER breakdown and optional time series. Empty ``positions`` returns HTTP 200 with ``status: 'syncing'`` when holdings are not loaded yet (e.g. Plaid sync).
  Scopes: ticker-returns
  Parameters:
  - `positions` (array, required): List of {ticker, weight} dicts or (ticker, weight) tuples; may be empty for sync polling.
  - `time_series` (boolean, optional, default=False): Include daily portfolio ER time series.
  - `years` (integer, optional, default=1): History span when time_series is True (1–15).
  Returns: **dict** — portfolio_risk_index, per_ticker, summary, _metadata; or status=syncing when positions empty.

### `post_portfolio_risk_snapshot_pdf` (aliases: —)
One-page PDF with L3 explained risk and hedge ratios. Returns ``(bytes, RiskLineage)``. Optional ``title`` (display name) and ``as_of_date`` (YYYY-MM-DD). For JSON, call the same route with ``format='json'`` via your HTTP client or use ``post_portfolio_risk_index`` / ``analyze_portfolio`` for structured metrics. Premium/cached endpoint — see OpenAPI and portal pricing.
  Scopes: portfolio-risk-snapshot
  Parameters:
  - `positions` (array, required): Mapping ticker→weight, or list of {ticker, weight} dicts.
  - `title` (string, optional): Optional report title (use title, not name).
  - `as_of_date` (string, optional): Optional YYYY-MM-DD override.
  Returns: **tuple[bytes, RiskLineage]** — Raw PDF bytes and response lineage.

### `get_rankings` (aliases: —)
Analyzes where a security sits in its sector/universe percentile for risk and return. Returns one row per (metric, cohort, window) with rank_ordinal, cohort_size, rank_percentile (100=best). DataFrame includes ranking_key, attrs['riskmodels_rankings_headline'], and riskmodels_warnings when cohort_size < 10. Default as_dataframe=True.
  Scopes: rankings
  Parameters:
  - `ticker` (string, required): US equity symbol.
  - `metric` (string, optional, enum=['mkt_cap', 'gross_return', 'sector_residual', 'subsector_residual', 'er_l1', 'er_l2', 'er_l3']): Optional filter; omit for full grid.
  - `cohort` (string, optional, enum=['universe', 'sector', 'subsector']): universe | sector | subsector; optional filter.
  - `window` (string, optional, enum=['1d', '21d', '63d', '252d']): Return window tag; optional filter.
  - `as_dataframe` (boolean, optional, default=True): If True, return pandas.DataFrame with SDK attrs (default).
  Returns: **pandas.DataFrame | dict** — Long rankings table or raw JSON.

### `get_top_rankings` (aliases: —)
Requires metric, cohort, window. limit 1–100 (default 10). Rows include ticker, rank_ordinal, cohort_size, rank_percentile; metric/cohort/window/ranking_key are broadcast for small-cohort warnings. attrs include riskmodels_rankings_headline and riskmodels_rankings_query JSON.
  Scopes: rankings
  Parameters:
  - `metric` (string, required, enum=['mkt_cap', 'gross_return', 'sector_residual', 'subsector_residual', 'er_l1', 'er_l2', 'er_l3']): Ranking metric key.
  - `cohort` (string, required, enum=['universe', 'sector', 'subsector']): Peer cohort.
  - `window` (string, required, enum=['1d', '21d', '63d', '252d']): Trailing window tag.
  - `limit` (integer, optional, default=10): Max names (1–100).
  - `as_dataframe` (boolean, optional, default=True): If True, return pandas.DataFrame with SDK attrs.
  Returns: **pandas.DataFrame | dict** — Leaderboard table or raw JSON.

### `screen_rankings` (aliases: —)
Server-side percentile/decile/sector filters over the full ds_rankings cross-section at one teo. Returns up to 500 rows (default 100).
  Scopes: rankings-screen
  Parameters:
  - `metric` (string, required, enum=['mkt_cap', 'gross_return', 'sector_residual', 'subsector_residual', 'er_l1', 'er_l2', 'er_l3']): Ranking metric key.
  - `cohort` (string, required, enum=['universe', 'sector', 'subsector']): Peer cohort: universe | sector | subsector.
  - `window` (string, required, enum=['1d', '21d', '63d', '252d']): Lookback window for the rank computation.
  - `min_percentile` (number, optional): Minimum rank_percentile inclusive (100 = best).
  - `decile` (integer, optional): Decile bucket 1=best.
  - `sector_filter` (string, optional): Sector ETF ticker filter.
  - `limit` (integer, optional, default=100): Max rows (1–500).
  Returns: **pandas.DataFrame | dict** — Filtered cross-section.

### `filter_universe_by_ranking` (aliases: filter_universe)
Calls screen_rankings with min_percentile (default 90) and limit up to 500. attrs include riskmodels_filter_note.
  Scopes: rankings
  Parameters:
  - `metric` (string, required, enum=['mkt_cap', 'gross_return', 'sector_residual', 'subsector_residual', 'er_l1', 'er_l2', 'er_l3']): Ranking metric key.
  - `cohort` (string, required, enum=['universe', 'sector', 'subsector']): Peer cohort.
  - `window` (string, required, enum=['1d', '21d', '63d', '252d']): Trailing window tag.
  - `min_percentile` (number, optional, default=90.0): Minimum rank_percentile inclusive (100 = best).
  - `limit` (integer, optional, default=500): Max rows returned (server cap 500).
  Returns: **pandas.DataFrame** — Filtered leaderboard subset.

### `get_l3_decomposition` (aliases: —)
Full L3 factor decomposition over time for one ticker.
  Scopes: risk-decomposition
  Parameters:
  - `ticker` (string, required): Symbol.
  - `market_factor_etf` (string, optional): Optional market ETF override (e.g. SPY).
  - `years` (integer, optional): History window in years. Omit to use the server default (1).
  - `validate` (string, optional, enum=['off', 'warn', 'error']): Validation on last row.
  Returns: **pandas.DataFrame** — Columns l3_market_hr, l3_*_er, …

### `get_lstar` (aliases: —)
Per-date recommended hedge level (L1/L2/L3) with dispatched hedge ratios, total explained-return, and daily residual return at the chosen level.
  Scopes: risk-decomposition, hedging
  Parameters:
  - `ticker` (string, required): Symbol.
  - `market_factor_etf` (string, optional): Optional market ETF override (e.g. SPY).
  - `years` (integer, optional, default=1): Calendar years of daily history (1–15).
  - `threshold` (number, optional, default=0.01): Marginal-ER threshold for L1/L2/L3 selection.
  Returns: **pandas.DataFrame** — Columns date, lstar, market_hr, sector_hr, subsector_hr, total_er, residual_return, …

### `batch_lstar` (aliases: —)
Up to 100 tickers: per-date Lstar level with dispatched hedge ratios and Lstar-dispatched daily residual return. JSON returns a results map; parquet/csv returns a long DataFrame. Use batch_lstar_to_dataframes() to split JSON into per-ticker frames.
  Scopes: batch-lstar
  Parameters:
  - `tickers` (array, required): Up to 100 symbols.
  - `market_factor_etf` (string, optional): Market factor ETF (default SPY).
  - `years` (integer, optional, default=1): Calendar years of daily history (1–15).
  - `threshold` (number, optional, default=0.01): Marginal-ER threshold for Lstar selection.
  - `format` (string, optional, default='json', enum=['json', 'parquet', 'csv']): json returns dict; tabular returns (DataFrame, lineage).
  Returns: **dict | tuple** — JSON BatchLstarResponse or (DataFrame, RiskLineage) for parquet/csv.

### `get_returns_decomposition` (aliases: —)
Daily gross return plus L1/L2/L3 factor, combined-factor, and residual return series. Optional include_lstar adds Lstar level and Lstar-dispatched residual return.
  Scopes: returns, risk-decomposition
  Parameters:
  - `ticker` (string, required): Symbol.
  - `market_factor_etf` (string, optional): Optional market ETF override (e.g. SPY).
  - `years` (integer, optional): Calendar years of daily history (1–10).
  - `include_lstar` (boolean, optional, default=False): Include lstar and lstar_residual_return columns.
  - `threshold` (number, optional, default=0.01): Marginal-ER threshold when deriving Lstar.
  Returns: **pandas.DataFrame** — Semantic gross/factor/combined/residual return columns by date.

### `get_universe_members` (aliases: —)
Active membership of a named universe at one trading day (latest by default). Active = monthly universe_mask AND daily validity gate. Symbols failing either gate are NOT in the response. Response carries members + a counts breakdown (active / in_universe_mask / inactive_from_validity) + a mask_as_of month-end stamp so callers can disambiguate mask-driven vs validity-driven membership changes. Foundational endpoint for any cross-sectional workflow that needs to align on the canonical universe without a local SDK cache.
  Scopes: universe-members
  Parameters:
  - `name` (string, required, enum=['uni_mc_50', 'uni_mc_500', 'uni_mc_1000', 'uni_mc_3000', 'uni_dv_50', 'uni_dv_500', 'uni_dv_1000', 'uni_dv_3000']): Universe label from the KNOWN_UNIVERSES registry.
  - `teo` (string, optional): Observation date YYYY-MM-DD; defaults to latest teo.
  Returns: **dict** — {universe, teo, mask_as_of, members[{symbol, ticker}], counts{active, in_universe_mask, inactive_from_validity}}.

### `get_residual_signal_basket` (aliases: —)
User-defined basket aggregator over the Phase D L3 residual mean-reversion signal. 1–500 tickers in one call; equal-weight default; optional weights[] aligned to tickers; optional signal_quality_min_quintile gate (Phase B: gross Sharpe lifts from ~0.79 to ~1.28 at quintile 5). Returns the weighted aggregate + decile and quality-quintile histograms + per-member rows. Tickers absent from ds_erm3_residual_signal are silently dropped — see coverage.missing_tickers on the response. Combo-input building block, NOT a standalone strategy.
  Scopes: residual-signal-basket
  Parameters:
  - `tickers` (array, required): 1–500 symbols to aggregate.
  - `weights` (array, optional): Non-negative weights aligned 1:1 with tickers; equal-weight when omitted.
  - `signal_quality_min_quintile` (integer, optional): Optional 1–5 gate on signal_quality_quintile. Below this, members appear in members[] but don't contribute to the aggregate.
  Returns: **dict** — {as_of_date, aggregate, coverage, members, capacity_note, methodology_link}.

### `get_etf_factor_returns` (aliases: —)
One-teo snapshot of close + trailing-window total returns (1d / 21d / 63d / 252d) for the public-scope factor ETF set: SPY + the 11 GICS sector SPDR ETFs (XLE/XLB/XLI/XLY/XLP/XLV/XLF/XLK/XLC/XLU/XLRE). The broader BWMACRO factor roster (subsectors, style, macro, broad-market) is intentionally NOT exposed through this endpoint — tickers outside the public scope return 400. Pairs with get_industry_panel for the daily 'what's happening at the market and sector index level' read.
  Scopes: etf, factor, sector, panel
  Parameters:
  - `sleeve` (string, optional, enum=['market', 'sector', 'all']): Filter to 'market' (SPY only), 'sector' (11 GICS sectors), or 'all' (default).
  - `tickers` (array, optional): Subset of in-scope tickers (intersected with sleeve filter).
  - `teo` (string, optional): Observation date YYYY-MM-DD (default latest teo in ds_etf).
  Returns: **dict** — {teo, filter, windows, rows[{ticker, sleeve, name, close, returns{1d,21d,63d,252d}}]}.

### `get_industry_panel` (aliases: —)
Cross-section of Vasicek industry peer β statistics: beta_mean, beta_variance, n_companies, total_log_mcap_weight by industry code and cascade level. Default by=level is one row per (industry, level); by=fact is one row per (industry, fact). Multi-fact cells are historical (last L3 day 2021-06-22).
  Scopes: industry, macro, stat-arb
  Parameters:
  - `market_factor_etf` (string, optional): Market factor ETF (default SPY).
  - `teo` (string, optional): Observation date YYYY-MM-DD (default latest).
  - `level` (string, optional, enum=['market', 'sector', 'subsector']): Optional cascade level filter.
  - `min_peers` (integer, optional): Minimum n_companies filter (applied per fact before any by=level collapse).
  - `by` (string, optional, enum=['level', 'fact']): Grouping. level (default) one row per industry×level; fact one row per industry×fact. 409 only on a leftover level-keyed vintage.
  Returns: **pandas.DataFrame** — Columns industry_code, level, beta_mean, beta_variance, n_companies, total_log_mcap_weight; n_facts on by=level, fact on by=fact. Envelope by/panel_key on df.attrs.

### `get_cohorts` (aliases: —)
Cross-sectional residual statistics by cohort (SPY + the 11 GICS sector SPDRs) at one teo. ERM3 residuals are fitted WITHOUT an intercept and therefore retain each stock's alpha, so the cross-sectional mean is NOT zero — residual_mean is the quantity you subtract to demean a relative-ranking signal at that level. residual_sd is the cross-sectional dispersion, i.e. how much selection opportunity a cohort holds; treat it as a conditioning and allocation input, not an alpha source, and read it alongside mean_pairwise_corr. Thin cohorts give meaningless statistics — filter with min_names and prefer n_effective over n_names for breadth. The subsector cohort slate is proprietary and not addressable.
  Scopes: cohort, residual, dispersion, demean
  Parameters:
  - `cohorts` (array, optional): Cohort tickers: SPY, XLE, XLB, XLI, XLY, XLP, XLV, XLF, XLK, XLC, XLU, XLRE. Default: all public cohorts.
  - `variables` (array, optional): Variable names. Default: residual_mean, residual_sd, mean_pairwise_corr, n_names, n_effective.
  - `teo` (string, optional): Observation date YYYY-MM-DD (default latest).
  - `min_names` (integer, optional): Drop cohorts with fewer members — their statistics are noise.
  Returns: **pandas.DataFrame** — Columns ticker, level, parent, plus one column per requested variable.

### `get_cohort_series` (aliases: —)
Cohort statistics over a date range, one series per cohort. This is the demeaning endpoint: request residual_mean at the level your residual is defined against and subtract it. Panel starts 2000-01-03, but full factor richness begins around 2006 — earlier history leans on proxy or synthetic backfill. Each cohort reports proxied_fraction, the share of returned days whose factor came from a substitute instrument; two sector cohorts are majority-proxied over the full panel, so a long-history chart that hides the substitution shows partly a different basket.
  Scopes: cohort, residual, dispersion, demean, time-series
  Parameters:
  - `cohorts` (array, optional): Cohort tickers. Default: all public cohorts.
  - `variables` (array, optional): Variable names.
  - `start_date` (string, optional): Window start YYYY-MM-DD (default panel start).
  - `end_date` (string, optional): Window end YYYY-MM-DD (default latest teo).
  - `min_names` (integer, optional): Drop days below this member count.
  Returns: **pandas.DataFrame** — Long-form: date, cohort, level, parent, plus one column per requested variable.

### `decompose_selection_vs_drift` (aliases: —)
Splits a book's realized residual return into SELECTION (what it earned by holding names that beat their cohort's average residual) and DRIFT (what it earned purely from net exposure to that average, which accrues on net weight regardless of selection skill). The two sum to the total exactly — an identity, not a fitted attribution. Answers 'was I paid for stock-picking, or for being net long the average stock?', which is answerable only because ERM3 fits residuals without an intercept and the cohort store exposes the resulting non-zero cross-sectional mean. Weights are treated as constant over the window and are NOT normalized — rescaling them changes the drift term. Positions that cannot be resolved are named in coverage.dropped. Realized historical attribution only; not a forecast, backtest, or recommendation.
  Scopes: cohort, attribution, portfolio, selection, drift
  Parameters:
  - `positions` (array, required): Positions as [{ticker, weight}] or a DataFrame with ticker/weight columns. Weight may be negative for a short. Max 500.
  - `level` (string, optional, enum=['market', 'sector']): Cascade level (default sector).
  - `start_date` (string, optional): Window start YYYY-MM-DD.
  - `end_date` (string, optional): Window end YYYY-MM-DD.
  - `min_names` (integer, optional): Ignore cohort means on days the cohort was thinner than this.
  Returns: **dict** — {level, range, coverage{requested,included,dropped}, totals{residual,selection,drift,selection_share}, by_cohort[], disclosures}.

### `get_factor_correlation` (aliases: —)
Measures exposure to macro-economic drivers like interest rates and volatility. Pearson/Spearman correlation between stock returns (gross or ERM3 residual) and daily macro factor returns (macro_factors table). Pass one ticker or a list for batch.
  Scopes: factor-correlation
  Parameters:
  - `ticker` (string | array, required): Symbol or list of symbols (batch).
  - `factors` (array, optional): bitcoin, gold, oil, dxy, vix, ust10y2y (default all six).
  - `return_type` (string, optional, default='l3_residual', enum=['gross', 'l1', 'l2', 'l3_residual']): Stock return series vs macro (gross or ERM3 residual).
  - `window_days` (integer, optional, default=252): Trailing paired-day window (20–2000).
  - `method` (string, optional, default='pearson', enum=['pearson', 'spearman']): Correlation estimator.
  - `as_dataframe` (boolean, optional, default=False): If True, one row per ticker (batch) or one row (single); SDK attrs + macro_corr_*.
  Returns: **dict | pandas.DataFrame** — Raw JSON or DataFrame with flattened macro_corr_* columns.

### `get_factor_correlation_single` (aliases: —)
Lightweight GET endpoint for single-ticker factor correlation. Preferred over get_factor_correlation() when analyzing one ticker at a time. Uses URL parameters and is more cache-friendly than the POST endpoint.
  Scopes: factor-correlation
  Parameters:
  - `ticker` (string, required): Symbol (e.g., 'AAPL', 'NVDA').
  - `factors` (array, optional): bitcoin, gold, oil, dxy, vix, ust10y2y (default all six).
  - `return_type` (string, optional, default='l3_residual', enum=['gross', 'l1', 'l2', 'l3_residual']): Stock return series vs macro (gross or ERM3 residual).
  - `window_days` (integer, optional, default=252): Trailing paired-day window (20–2000).
  - `method` (string, optional, default='pearson', enum=['pearson', 'spearman']): Correlation estimator.
  - `as_dataframe` (boolean, optional, default=False): If True, one-row DataFrame with macro_corr_* and combined ERM3+macro legend attrs.
  Returns: **dict | pandas.DataFrame** — API JSON or one-row frame with macro_corr_* columns and SDK attrs.

### `get_macro_factor_series` (aliases: —)
Long-format rows from macro_factors (factor_key, teo, return_gross) without a stock ticker. Use for charts or offline checks; correlation vs equities uses get_factor_correlation / get_factor_correlation_single.
  Scopes: macro-factor-series
  Parameters:
  - `factors` (array, optional): bitcoin, gold, oil, dxy, vix, ust10y2y (default all six).
  - `start` (string, optional): Inclusive YYYY-MM-DD (default: five calendar years before end).
  - `end` (string, optional): Inclusive YYYY-MM-DD (default: today UTC).
  - `as_dataframe` (boolean, optional, default=False): If True, return only series[] as a long DataFrame with attrs.
  Returns: **dict | pandas.DataFrame** — Full API JSON or long DataFrame of macro factor rows.

### `batch_analyze` (aliases: batch)
Batch endpoint with explicit metrics whitelist. Parquet/CSV returns a long table; wire l1/l2/l3 are renamed to l3_market_hr, l3_sector_hr, l3_subsector_hr in DataFrames.
  Scopes: batch-analysis
  Parameters:
  - `tickers` (array, required): Up to 100 symbols.
  - `metrics` (array, required): Requested payload blocks per ticker.
  - `years` (integer, optional, default=1): History for returns / l3_decomposition.
  - `format` (string, optional, default='json', enum=['json', 'parquet', 'csv']): json returns dict; tabular returns (DataFrame, lineage).
  Returns: **dict | tuple** — JSON BatchAnalyzeResponse, or (pandas.DataFrame, RiskLineage) for parquet/csv export.

### `analyze_portfolio` (aliases: analyze)
Client-side holdings-weighted means of scalar HRs from full_metrics. Optional returns_long / xarray panel when include_returns_panel=True.
  Scopes: batch-analysis
  Parameters:
  - `positions` (object, required): Map ticker → weight (normalized to sum 1).
  - `metrics` (array, optional): Default full_metrics + hedge_ratios; add returns for panel.
  - `years` (integer, optional, default=1): Batch history window when returns requested.
  - `validate` (string, optional, enum=['off', 'warn', 'error']): Per-ticker validation mode.
  - `include_returns_panel` (boolean, optional, default=False): If True, fetch returns and attach returns_long / xarray panel.
  - `er_tolerance` (number, optional): L3 ER sum tolerance (default from client).
  Returns: **PortfolioAnalysis** — Dataclass with to_llm_context().

### `pair_trade_neutralization` (aliases: pair_trade)
Fetches metrics for both legs, nets their ERM3 factor exposures, and returns the hedge trades at four levels (naive, +market, +sector, +subsector) with a leverage-cap-aware recommended level. Client-side composition over get_metrics — same billing as two get_metrics calls.
  Scopes: ticker-returns (OAuth)
  Parameters:
  - `long_ticker` (string, required): Symbol held long (e.g. INTC).
  - `short_ticker` (string, required): Symbol sold short (e.g. AMD).
  - `dollars` (number, required): Per-leg notional in dollars (> 0); legs sized equally.
  - `leverage_cap` (number, optional): Override hedge-overlay gross cap (default: ticker's leverage_cap_applied, else 2.0).
  Returns: **PairTradeNeutralization** — Dataclass with levels (naive/L1/L2/L3), recommended_level, to_dataframe().

### `get_dataset` (aliases: get_cube, get_panel)
Batch returns as a multi-index cube for broadcasted portfolio math.
  Scopes: batch-analysis
  Parameters:
  - `tickers` (array, required): Universe slice (chunk if >100).
  - `years` (integer, optional, default=1): History window.
  - `format` (string, optional, default='parquet', enum=['parquet', 'csv']): Tabular batch only (not json).
  Returns: **xarray.Dataset** — Needs pip install riskmodels-py[xarray].

### `search_tickers` (aliases: —)
Search or filter tickers; DataFrame includes SDK attrs when as_dataframe=True.
  Scopes: —
  Parameters:
  - `search` (string, optional): Substring search.
  - `mag7` (boolean, optional): MAG7 shortcut when supported.
  - `include_metadata` (boolean, optional): Include sector/ETF metadata when supported.
  - `as_dataframe` (boolean, optional, default=True): Return pandas.DataFrame with attrs.
  Returns: **pandas.DataFrame | list** — Symbols or rows.

### `discover` (aliases: —)
Emit Markdown or JSON describing methods, parameters, costs, limits, snippets, and named SDK contributors (``contributors`` key in JSON). Use format=json with Claude Desktop / MCP-style hosts to synthesize tool definitions.
  Scopes: —
  Parameters:
  - `format` (string, optional, default='markdown', enum=['markdown', 'json']): json returns machine-readable spec (this document).
  - `to_stdout` (boolean, optional, default=True): Print result to stdout.
  - `live` (boolean, optional, default=False): Append live /tickers ping (may require auth).
  Returns: **string | dict** — Markdown str or DISCOVER_SPEC dict (includes ``contributors`` list).


## Snippets
### metrics
```python
client.get_metrics('NVDA', as_dataframe=True)
```
### metrics_macro
```python
client.get_metrics_with_macro_correlation('NVDA', factors=['bitcoin','vix'], return_type='l3_residual')
```
### plaid_holdings
```python
client.get_plaid_holdings()  # API key needs plaid:holdings scope when scopes are set
```
### portfolio_risk_index
```python
client.post_portfolio_risk_index([])  # empty → check body['status']=='syncing'
```
### portfolio_risk_snapshot_pdf
```python
pdf_bytes, _ = client.post_portfolio_risk_snapshot_pdf([('NVDA', 0.5), ('AAPL', 0.5)])
```
### rankings_ticker
```python
client.get_rankings('NVDA', as_dataframe=True)
```
### rankings_top
```python
client.get_top_rankings(metric='subsector_residual', cohort='subsector', window='252d', limit=10)
```
### rankings_filter
```python
client.filter_universe_by_ranking(metric='er_l3', cohort='universe', window='252d', min_percentile=90)
```
### rankings_badge_shields
```python
https://img.shields.io/endpoint?url=https://riskmodels.app/api/rankings/AAPL/badge
```
### github_ranking_png
```python
scripts/generate_readme_assets.py  # writes assets/*.png from get_rankings + MAG7 POST /correlation
```
### portfolio
```python
client.analyze_portfolio({'NVDA': 0.4, 'AAPL': 0.6})
```
### pair_trade
```python
client.pair_trade_neutralization('INTC', 'AMD', 10_000)  # -> recommended_level, levels[]
```
### xarray
```python
ds = client.get_dataset(['AAPL','MSFT'], years=5)  # pip install riskmodels-py[xarray]
```
### discover_json
```python
spec = client.discover(format="json", to_stdout=False)
```

## Column note
Batch Parquet/CSV columns l1,l2,l3 are the three rolling L3 component HR series (market, sector, subsector), renamed in the SDK to l3_market_hr, l3_sector_hr, l3_subsector_hr.

## Contributors
Thank you to everyone who improves this SDK. Named contributors below are credited for substantive work; the same list ships in ``client.discover(format='json')`` under ``contributors``.
- *(No named entries in this build — maintainers add credits in ``riskmodels/contributors.py`` when merging PRs.)*

## Links
{
  "api_base": "https://riskmodels.app/api",
  "methodology": "https://riskmodels.app/docs/methodology"
}
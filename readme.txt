this app is a investment counselor.to help investor for investment decision-making.
the user can access app which run on local by web and to get infomation.
this app developed by python 3.12.
the function of the app is by following:
**Mission Objective:** Systematically evaluate the global equity investment value of enterprises over the next 5 years, following the steps below, to ultimately output a list of 20 enterprises worthy of investment:

1.  **Institution Screening & List Finalization**
    *   **Objective:** Construct a replicable pool of institutions with global coverage and industry diversity.
    *   **Operation:** First, establish a candidate pool (≥30 institutions) and score them based on institution type, geographical coverage, industry expertise, report frequency, and data accessibility. Then, filter down to a final list of 20 institutions based on scores.
    *   **Output:** List of institutions.

2.  **Report Collection & Content Extraction**
    *   **Data Source Categorization:** Public research reports, regulatory filings, company annual reports, and public prospectuses.
    *   **Capture & Storage:** Record metadata of original documents (release date, version, language, URL/PDF hash).
    *   **Information Extraction:** Use a structured template to extract key elements (industry conclusions, growth rate forecasts, risk alerts, rating changes, index rules), preserving original text excerpts and machine-readable summaries.
    *   **Output:** Standardized database and traceable original text index.

3.  **Investment Indicator System Construction**
    *   **Financial Indicator Definition:** Clarify calculation methods and adjustments (e.g., ROE excluding one-off items, definition of recurring free cash flow, non-recurring gain/loss adjustments).
    *   **Non-financial Indicator Quantification:** Use multi-source weighted scores for ESG (MSCI, Sustainalytics, company disclosures); quantify supply chain stability using supplier concentration, geopolitical risk exposure, and alternative supplier scores; construct a policy risk index using event frequency and impact magnitude.
    *   **Model Integration:** Deconstruct three investment philosophies into quantifiable sub-modules:
        *   **Value Investing (Buffett):** Long-term Discounted Cash Flow (DCF) and a robust margin of safety.
        *   **Industry Rotation (Temasek-style):** Industry cyclicality and relative valuation momentum signals.
        *   **Sovereign Fund Risk Control:** Asset diversification, maximum single exposure limits, and scenario stress testing.
    *   **Weighting & Combination:** Use transparent weight setting or historically backtested optimized weights, providing alternative weighting schemes for sensitivity testing.

4.  **Enterprise Investment Value Assessment Process**
    *   **Quantitative Screening:** Apply tiered screening (liquidity & market cap thresholds → financial health → valuation attractiveness → risk factors), recording the reason for passing/elimination at each tier.
    *   **Qualitative Supplementation:** Assess shortlisted companies on governance, economic moat, technological barriers, and regulatory sensitivity, citing evidence from original institution reports.
    *   **Comprehensive Scoring & Tiering:** Construct overall and sub-dimensional scores, outputting three-tiered recommendations ("Priority Research / Allocatable / Avoid") based on scoring.
    *   **Investment Recommendations:** Provide target position ranges, industry allocation suggestions, hedging & stop-loss rules, and holding period assumptions.

5.  **Final Screening & Delivery**
    *   **Parallel Screening Methods:** Concurrently run DCF, Magic Formula, key ratio, and earnings quality screenings, using cross-validation to identify consistently undervalued targets.
    *   **Crowding & Liquidity Constraints:** Exclude "crowded trade" risks using metrics like holding concentration, short interest, and trading volume.
    *   **Output List:** Provide a list of 20 companies, attached with detailed score breakdowns, DCF assumptions, sensitivity analysis, key risk points, and actionable trade recommendations for each company.
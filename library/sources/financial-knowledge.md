# Financial Knowledge

Google Doc id `1ehYW9_TwxuF8BHVWyx6uunV7FRStkb8xGCy-gzo3POw`. Last edited in Drive 28 Nov 2026, 10:32 Europe/London. Terms and methods. Not a trade instruction.

A **distributed system** is a collection of independent computers—called nodes—that communicate over a network and coordinate their actions to achieve a common goal while appearing as a single system to users 

RPI / RPi (often “Raspberry Pi”)

* Meaning: Usually shorthand for a Raspberry Pi, a small single-board computer.  
* What it means for you: In trading/finance setups it’s commonly used to run always-on lightweight jobs (price trackers, alerting bots, simple dashboards, data collectors). If you’re not running your own tooling, it may be irrelevant to your investing decisions.

SABR math model (usually written “SABR”)

* Meaning: A quantitative finance model (“Stochastic Alpha Beta Rho”) used to describe/fit implied volatility—most commonly for options (and often interest-rate derivatives).  
* What it means for you: It matters if you trade or are exposed to options/structured products, because it affects option prices, “vol surfaces,” and risk metrics (e.g., how sensitive pricing is to volatility).

CLI / Bash

* Meaning: CLI \= Command Line Interface. Bash \= a common command-line shell on Linux/macOS.  
* What it means for you: It’s how people run scripts/tools to pull market data, backtest strategies, automate reports, or run trading/analytics pipelines.

—\_

An NPU, or **Neural Processing Unit**, is a specialized computer chip designed to run artificial intelligence (AI) and machine learning tasks quickly and efficiently. It handles heavy math operations for AI models, freeing up your main processor and saving battery power 

Why run Virtual Machine (environment)? 

* Dependency isolation — each project can use different package versions without conflicts.  
* Reproducibility — you can recreate the exact same environment on another machine.  
* Safer experimentation — install/uninstall packages without messing up your system Python.  
* Cleaner projects — all project-specific dependencies stay contained within the project.  
* Easier debugging — fewer mysterious conflicts caused by packages installed elsewhere.  
* Version control — use a requirements.txt or pyproject.toml to record exactly what the project needs.  
* AI coding tools — Cursor/Claude can install and modify project dependencies without affecting unrelated projects.  
* Easy cleanup — delete the .venv folder and recreate it from your dependency file.  
* Multiple Python versions — different projects can use different Python versions/environments.  
* Deployment consistency — the environment used locally can more closely match the production environment.


  
Bays theorem 

- You know that **most of the candies in the box are red**  
- But you also know something else:  
   **Red candies are wrapped in shiny paper more often than blue candies**  
- **Now you reach into a box ad get a shiny candy**   
- Now that you saw the clue, here’s the updated chance it’s red\!”  
  - So in other words is you adjust your knowledge with the knowledge of prior information & with this new variable. 

## AI

- Backpropagation (backward propagation of errors) is the foundational algorithm that trains artificial neural networks. By applying calculus—specifically the chain rule—it efficiently calculates how much each connection (weight) contributed to the model's prediction error, allowing the network to adjust itself and improve its accuracy 

- **AI inference** is the process of running new data through a pre-trained model to generate a prediction, decision, or piece of content. 

- An **AI agent harness** is the software infrastructure that wraps around an AI model, acting as its "operating system". While the language model acts as the brain that generates logic and decisions, the harness is everything else—the tools, memory, and guardrails—that allows the AI to autonomously execute real-world tasks.The simplest definition is: Agent \= Model \+ Harness

- RAG:   
  \- Step 1: Input – You type your question into the app.Step 2: RAG Application (Mid-Process) – The system intercepts your question, searches your data, and glues the facts directly to your question.Step 3: Output – The AI reads this combined prompt and types the answer.  
- Backpropagation (short for "backward propagation of errors") is the foundational algorithm used to train artificial neural networks. By applying the mathematical chain rule, it efficiently calculates how much every weight and bias contributed to the model's prediction error (the gradient), allowing an optimizer like gradient descent to minimize that error.

- An MCP (Model Context Protocol) server is a lightweight bridge that securely connects AI models to external tools and data sources. Often described as the "USB-C for AI," it eliminates the need for custom integrations, allowing any compatible AI (like Claude or ChatGPT) to seamlessly access file systems, databases, and  (simialr to API, but build specifically for AI)   
- 

- Meta-labelling is a financial machine learning technique, introduced by Marcos Lopez de Prado, that acts as a secondary model to filter false positive signals from a primary trading strategy. It determines whether to take a trade (1) or skip it (0) to improve position sizing and reduce drawdown, often using methods like the triple barrier method. 

- Convex analysis is the branch of mathematics studying properties of convex sets and functions, serving as the foundation for convex optimization, which seeks to minimize convex functions over convex sets. It focuses on global rather than local characteristics, with key applications in optimization theory, mathematical economics, and control systems

## **To add:** 

- quadratic equation for stock price   
- A surrogate model is a mathematical model that approximates the output of a complex system when the actual output is difficult to measure or calculate.  
- Power bi can be used for real time analytics too \- through low-latency environments which are setup by connectiinvity to exchange (or other source), integrity and efifciancy of data transposition across platforms/domains. (this can be also my entry point for the field of hedge funds).   
- Aggregated \- summarised into metrics   
- 

# Dragging

- . quadratic equation for stock price   
- 

“Stochastic & all:: 

- And the stochastic portfolio theory.   
- Gabriel’s advise  
  - Overfitting a model   
  - Ensuring data is coherent (cleansing)   
  - Changing pricnipleas as investment horizon (to tests against the “

- “Tail dependence is when the correlation between two variables increases as you get "further" in the tail (either or both) of the distribution. Compare a Clayton copula with a Frank copula. The Clayton has left-tail dependance.”  
- “We want flexible and reversible decisions”. 


## **Bayesian model:** 

Building bayesian model:   
Bayesian Linear Regression for expected returns.  
Bayesian Hierarchical Models for modeling multiple assets.  
Bayesian Portfolio Optimization for determining optimal weights based on posterior distributions.  
Goal of the Model: Are you aiming to maximize returns, minimize risk, or achieve a certain level of return with minimal risk? What specific metrics do you want to optimize (e.g., Sharpe Ratio, Sortino Ratio)?  
6\. Computation Preferences  
Sampling Method: If using MCMC, do you have preferences for the sampling method (e.g., Metropolis-Hastings, Hamiltonian Monte Carlo)?  
Software Preferences: Are you using Python with libraries like PyMC3, PyMC4, or TensorFlow Probability, or do you have any other preferences?  
Constraints on Weights: Are there any constraints for the portfolio (e.g., no short selling, minimum investment in certain assets)?  
Time Horizon: The investment horizon (short-term, medium-term, long-term) can affect the choice of priors.  
full\>\>  
1\. Asset Information  
Tickers/Symbols: List of the asset tickers (stocks, ETFs, etc.) you want to include in the portfolio.  
Historical Data: If you have any specific historical data, such as returns or prices, you can provide it. Otherwise, I can fetch it using yfinance.  
2\. Prior Distributions  
Expected Returns: Do you have prior beliefs about the expected returns for each asset? If so, please provide:  
Mean returns (or a distribution like normal distribution parameters: mean and standard deviation).  
Risk/Volatility: Do you have prior beliefs about the risk or volatility (standard deviation) of the assets?  
3\. Market Information  
Risk-Free Rate: The current risk-free rate (e.g., from government bonds) to use in the model.  
Market Conditions: Any assumptions or specific market conditions that should be taken into account.  
4\. Model Type  
Type of Bayesian Model: What type of Bayesian approach are you interested in? Some options include:  
Bayesian Linear Regression for expected returns.  
Bayesian Hierarchical Models for modeling multiple assets.  
Bayesian Portfolio Optimization for determining optimal weights based on posterior distributions.  
5\. Objective  
Goal of the Model: Are you aiming to maximize returns, minimize risk, or achieve a certain level of return with minimal risk? What specific metrics do you want to optimize (e.g., Sharpe Ratio, Sortino Ratio)?  
6\. Computation Preferences  
Sampling Method: If using MCMC, do you have preferences for the sampling method (e.g., Metropolis-Hastings, Hamiltonian Monte Carlo)?  
Software Preferences: Are you using Python with libraries like PyMC3, PyMC4, or TensorFlow Probability, or do you have any other preferences?  
7\. Additional Constraints  
Constraints on Weights: Are there any constraints for the portfolio (e.g., no short selling, minimum investment in certain assets)?  
Time Horizon: The investment horizon (short-term, medium-term, long-term) can affect the choice of priors.

# All

### Book references & to read 

- Walk forward analysis \- bafrizio bocca and christianno raco. Systems tic trader (from the trading systems book 8.4)   
- Citadel quant quote:   
  - If you do not know the market \- you can have a trend following systems and a counter-trend systems to trade all markets and counter trend to the traditionally choppy markets   
- 

## **Instruments & platforms & derivatives**

* fix protocol (fin info exchange) 

is an open electronic communications protocol designed to standardise and streamline electronic communications in the financial services industry supporting multiple formats and types of communications between financial entities including trade allocation, order submissions, order changes, execution reporting and advertisements.  
Fix \- connectivity, across the EMS and to Charles river and other agents. Just need to ensure these are correct for each broker/vendor) 

* Itil tools \- tools that help manage work of organisations, ServiceNow, Jira   
* hierarchical risk parity (HRP)

 a modern portfolio optimization technique that takes into account the hierarchical structure of asset classes and their correlations. It aims to create a well-diversified portfolio by allocating weights to asset classes based on their risk contributions

* NCD, negotiable certificate of deposit. 

A negotiable certificate of deposit (NCD) is a short-term, large-denomination, interest-bearing bank deposit that can be traded between parties through money brokers:

* Difference between CFD and options:

In a CFD, you're agreeing to exchange the variation in the price of an asset from when you open your position to when you close it. With an option, you're buying or selling the right (but not the obligation) to trade an asset at a fixed price.

* Structured products. 

Structured products often combine a debt security (like a bond) with an embedded derivative (such as an option). This allows for a variety of payoff structures based on the performance of an underlying asset or index.

* Future rolls

Future rolls involve closing out an expiring futures contract and opening a new one with a later expiration date to maintain market exposure or avoid physical delivery

### Equity classes: 

* Consumer staples (essentials: 

In demand irregardless of business cycles 

* Banks 

will outperform heavily in times of high interest rates (BUT, they will endure a strong correction once interest rates start to come down)

* Consumer discretionary (luxury, non essential) 

Performes well during cycle rise, underperformance in downturn

* Healthcare: 

Defensive. Provides stability in downturns and moderate growth during expansions

* Energy

Struggle during downturn depending on commodity prices. Performs well at expansion. 

* Utilities   
* Tech   
* Industrials 

Companies like: aerospace, manufacturing.   
Highly cyclical. Benefits from economic expansion and infrastructure development. 

* Materials 

Most Cyclical 

* Real estate 

Cyclical. Particularly hit with higher interest rates (commercial property may differ) 

* Communication services 

Mixed, can perform well. Generally stable but can growth in downturn too if there is new tech, 

* The Equity Risk Premium (ERP)

 is the extra return that investors expect to receive from investing in stocks (equities) over a risk-free asse (For example, if the stock market is expected to return 8% and the risk-free rate is 3%, the ERP is 5%.)

## **\*Fixed income** 

* Corporate bond \- corporate debt, loan   
* Convertible bond structure

where you have the option to own part of the business isnt really what us attractive, instead we are in it to get the uplift of an equity rally. The convertible bond will participate in that whilst also protecting against an equity crash because it has a fixed income portion as well. 

* \*\*Bond conformity\*\* ensures a bond meets legal, market, and contractual obligations.  
* Bond convergin 

In simple terms, bond converging refers to a situation where the price of a bond gets closer to its face value as it approaches its maturity date.  
When a bond is first issued, its price can fluctuate due to changes in interest rates or the financial health of the issuer. However, as the bond gets closer to maturity, the price tends to converge (move closer) to its face value (the amount the bondholder will receive when the bond matures). This is because, at maturity, the issuer is obligated to repay the bondholder the full face value, regardless of the bond's market price before that.  
So, if a bond is trading below its face value (at a discount), its price will likely rise toward the face value as maturity approaches. If it's trading above face value (at a premium), its price will typically decrease to match the face value

* Macalay duration \- is the weighted average of the time to receive the cash flows from a bond. 

Macaulay duration is a metric that estimates how sensitive a bond's market value is to interest rate changes. It's calculated as the weighted average time until a bond's cash flows are received, measured in years. The weight of each cash flow is determined by dividing its present value by the bond's price.

* Effective duration. 

The effective duration helps calculate the volatility of interest rates in relation to the yield curve and therefore the expected cash flows from the bond. Effective duration calculates the expected price decline of a bond when interest rates rise by 1%.	

* Modified duration 

Modified duration is a formula that estimates how a bond's price will change in response to a 1% change in interest rates.(vega for derivatives) 

* Spread duration 

Spread duration is a metric that measures the sensitivity of a security's price to changes in its credit spread. Credit spread is the difference between a security's yield and the yield of a benchmark rate, such as a government bond yield or cash interest rate. Spread duration is measured in years and is often used by bond investors to assess a bond's price sensitivity

* Clearing: 

Clearing regulatory requirements are mandatory rules that apply to certain over-the-counter (OTC) derivative contracts. These requirements are intended to mitigate risk and ensure that contracts are centrally cleared through Central Counterparty Clearing (CCPs)

* Total return swap (TRS) 

A total return swap is a swap agreement in which one party makes payments based on a set rate, either fixed or variable, while the other party makes payments based on the return of an underlying asset, which includes both the income it generates and any capital gains  
 In total return swaps, the underlying asset, referred to as the reference asset, is usually an equity index, a basket of loans, or bonds. The asset is owned by the party receiving the set rate payment.

- Assume that two parties enter into a one-year total return swap in which one party receives the London Interbank Offered Rate (LIBOR) in addition to a fixed margin of 2%. The other party receives the total return of the Standard & Poor's 500 Index (S\&P 500\) on a principal amount of \$1 million.  
- After one year, if LIBOR is 3.5% and the S\&P 500 appreciates by 15%, the first party pays the second party 15% and receives 5.5%. The payment is netted at the end of the swap with the second party receiving a payment of \$95,000, or \[\$1 million x (15% \- 5.5%)\].   
- Conversely, consider that rather than appreciating, the S\&P 500 falls by 15%. The first party would receive 15% in addition to the LIBOR rate plus the fixed margin, and the payment netted to the first party would be \$205,000, or \[\$1 million x (15% \+ 5.5%)\].  
* A credit default swap (CDS) is a contract between two parties in which one party purchases protection from another party against losses from the default of a borrower for a defined period of time. Involves periodic cashflow.   
* Single Name Credit Default Swaps (SN CDS) 

A single-name credit default swap (CDS) is a derivative contract between two parties that is based on the credit risk of a single borrower, such as a corporation or sovereign. The buyer of protection pays the seller of protection in exchange for compensation if the reference entity, or borrower,

* A commodity swap is a derivative contract between two parties that involves exchanging cash flows based on the price of a commodity over a set period of time  
* CLO \- collaterlisd loan obligation, 

Set of loans bundled into one instrument. 

* Syndicated loan

is a form of loan business in which two or more lenders jointly provide loans for one or more borrowers on the same loan terms and with different duties and sign the same loan agreement

* A currency swap, also known as a cross-currency swap contract, is a financial agreement between two parties to exchange interest and sometimes principal in one currency for the same in another currency. The exchange usually takes place at a predetermined date in the future. (periodic cash flow exchanges).   
* Credit-Linked Note (CLN):

 In this case, the credit risk is transferred to the buyer (investor) through a note or bond. The buyer agrees to take on a certain level of credit risk in exchange for regular coupon payments. If a credit event (e.g., default) occurs, the buyer bears the loss. However, the underlying assets that generate this risk remain on the seller’s balance sheet.

* Yield Curve

The yield curve is a graphical representation that shows the relationship between the interest rates (or yields) of bonds with different maturities but similar credit quality. It plays a crucial role in the fixed income markets as it helps investors understand the term structure of interest rates, which is essential for making investment decisions, pricing bonds, and assessing economic conditions.  
\>\>Inverted yield curve: (common when interest rates today are higher than historic, but not static at this rate as ie an instrument to fight inflation)  
An inverted yield curve is a graph that shows when short-term debt securities have higher yields than long-term debt securities with the same credit risk profile.  
\>\>Postiei yield curve,   
Short term yield offer less interest than the longer term.   
\>\>

* Convexity in fixed income

In fixed income, convexity is a mathematical concept that measures how a bond's duration changes as interest rates change. It also compares a bond's upside price potential to its downside risk.

* Negative convexity bonds are 

bonds where price rises slower when yields drop and falls faster when yields rise. Common examples include callable bonds and mortgage-backed securities (MBS), due to early repayment risks.

* Bond Investment strategies:

![][image1]

* Primary markets is where bonds are issued, secondary markets is where they are traded.  
* IRS

An IRS is a financial contract where two parties exchange interest rate payments. Typically, one party pays a fixed interest rate and receives a floating interest rate, and the other party does the opposite. It’s used to manage or hedge against interest rate risk.

* TRS

A TRS is a swap agreement where one party pays the total return of a specific asset (like a bond or equity) and receives a regular fixed or floating interest rate in return. This allows the receiving party to gain exposure to the asset without actually owning it.

* Rates

In fixed income, "rates" typically refer to interest rates. This includes various rates like government bond yields, LIBOR ( SONIA) (London Interbank Offered Rate), and central bank rates (like the Federal Reserve's federal funds rate). Interest rates influence the price and yield of bonds and other fixed-income securities.

* NDF \- non deliverable forwards 

NDFs are a type of forward contract used in foreign exchange markets where the physical delivery of the currency is not possible (often due to currency controls). Instead, the contract is settled in cash, based on the difference between the agreed-upon rate and the actual market rate at maturity.

* Spread: 

Investors use the spread as in indication of the relative pricing or valuation of a bond. If one bond yields 3% and another yields 1%, the yield spread is 2% \-- which typically would be expressed as '200 basis points'.

* NMD, non maturing deposits. 

Non-maturity deposits (NMDs), such as retail savings, interest and non-interest-bearing checking and money-market accounts have no stated maturities.

* Qualifying money market funds  (low fees)

funds invest in very low-risk, short-term securities like government bonds, certificates of deposit, and commercial paper from reputable companies

* Clean price of a bond \-The price excluding accrued interest.  
* Indenture 

The term used to refer to the legal contract that describes the form of the bond, the issuer's obligations, and the investor's rights is:

* Nominal interest rates: 

The nominal interest rate, or coupon rate, is the actual price borrowers pay lenders, without accounting for any other economic factors.

* Real Interest Rates 

The real interest rate accounts for inflation, giving a more precise reading of a borrower's buying power after the position has been redeemed.

* Effective interest rate: 

The effective interest rate includes the impact of compounding, in which a bond might pay interest annually but compounds semiannually, increasing the overall return.

* Callable Bond 

A callable bond, also known as a redeemable bond, is a bond that allows the issuer to redeem the bond before its maturity date. The issuer has the right, but not the obligation, to call the bond. When an issuer calls its bonds, it pays investors the call price, which is usually the face value of the bond, plus accrued interest to date. 

* Puttable Bond:

A puttable bond is a debt security that gives the bondholder the option to sell the bond back to the issuer before it matures. The bondholder has the right, but not the obligation, to exercise the put option on one or more specified dates and demand early repayment of the principal

* Key Rate Duration:

Key Rate Duration, also known as Partial Duration, measures the sensitivity of a bond's price to changes in interest rates at specific points on the yield curve.

* Interpretation: It provides information about how a bond's price will change with changes in interest rates at different maturities. This can be useful for managing interest rate risk across specific maturity segments of the yield curve.  
* The Global Master Repurchase Agreement (GMRA) is a legal contract that governs repo transactions

1\. G-Spread (Government Spread):

* The G-spread is the difference between the bond's yield to maturity (YTM) and the yield on a government bond of the same maturity.

2\. I-Spread (Interpolated Spread):

* The I-spread is the difference between the bond's YTM and the swap rate for the same maturity.

3\. Z-Spread (Zero-volatility Spread): \- most accurate 

* The Z-spread is the spread added to each maturity of the zero-coupon curve that makes the present value of the bond’s future cash flows equal to its current market price.

4\. Option-Adjusted Spread (OAS):

* The OAS is the Z-spread with the option effects subtracted. This adjustment is necessary when the bond has an embedded option, like a call or put option.

### Market: 

* The term structure of the US mortgage market refers to the relationship between mortgage interest rates and the maturity lengths of those mortgages. This structure is similar to the yield curve in the bond market, which plots yields (interest rates) against different maturities.  
  * \>\>\>\>This indicates that there is statistically significant evidence that the term structure of the US mortgage market influences the Federal Reserve's rate hike decisions.

## **\*Options:** 

* Put call parity 

By using the put-call parity formula, you can ensure that options are priced correctly according to the principle of no arbitrage, and you can solve for unknown option prices if other variables are known.

* Time Decay (Theta)

Theta measures how much the price of an option decreases as it approaches its expiration date, assuming all other factors remain constant. It is one of the "Greeks" in options trading.

Theta is typically negative for both call and put options, indicating that the value of the option decreases as time passes.

* Smile (implied volatility drawing)

 refers to the pattern observed when plotting the implied volatility of options against different strike prices, typically for a fixed expiration date. The term "smile" comes from the shape of the curve, which often forms a smile-like pattern, indicating that options with strike prices far from the underlying asset's current price (either deep in-the-money or out-of-the-money) tend to have higher implied volatility than at-the-money options.

\> or recalculating the option price with blackscholes model over and  over. 

## **\*Financial Terms** 

* Risk premium 

A risk premium is a measure of excess return that is required by an individual to compensate being subjected to an increased level of risk

* stochastic processes (modelling) 

Stochastic modeling is a form of financial model that is used to help make investment decisions. This type of modeling forecasts the probability of various outcomes under different conditions, using random variables.

* weak law of large numbers (WLLN)

 Imagine you're flipping a fair coin. You know that the probability of getting heads is 50%. If you flip the coin only a few times, you might not get exactly 50% heads. But if you keep flipping the coin more and more times, the proportion of heads will get closer and closer to 50%. \- proves that it will come closer to 50% over time. 

### Fund structures:

* KID,

or Key Information Document, is a concise, standardized document designed to provide essential information about investment products to retail investors. It aims to enhance transparency and help investors make informed decisions by summarizing the key aspects of an investment product.

* UCITS funds \- Undertakings for Collective Investment in Transferable Securities (distinct feature \- liquid)

A UCITS, however, will invest more specifically into liquid financial assets such as bonds, shares and money market instruments  
The ﬂexibility of UCITS is evident in that they may be set up as a single fund or as an umbrella fund that is comprised of several ring-fenced sub-funds, each with a different investment objective and policy  
Each sub-fund is treated as a separate entity, with the assets and liabilities segregated from other sub-funds within the umbrella UCITS fund. Management of each sub-fund can be performed by a different investment manager and sub-funds are permitted to invest in each other, subject to certain investment restrictions.

* Umbrella Fund \- An Umbrella Fund is a retirement fund which allows multiple unrelated employers to join the fund, compared to a stand-alone fund which is usually set up by a single employer for its employees.  
* Sicav (similar to etf) \- open ended 

SICAV stands for Société d'Investissement à Capital Variable, or investment company with variable capital (also known as an 'open-ended investment company') and which issues shares. With SICAVs, the fund itself is a stock corporation and thus a legal entity.

* ETF \- a publicly traded passive portfolio.   
  * Can be established as a UCITS and AIF (alternative investment fund).  
* Money Market Funds (MMFs)  
* Hedge funds (open ended)  
* Closed end fund \- fund with limited number of shares issued.   
* Alternative investment funds (AIF) \- collective investment 

The Alternative Investment Fund Managers Directive (AIFMD), implemented in July 2013, has transformed the EU regulatory landscape in the alternatives space. All non UCITS funds, or Alternative investment Funds (AIFs) are covered by AIFMD which has introduced new organisational, operational, transparency and conduct of business requirements on AIFMs and the funds they manage.

* Unit trusts (open ended)

Unit Trust is a contractual fund structure constituted by a trust deed between a trustee and a management company (manager) under the Unit Trusts Act, 1990\. A Unit Trust is not a separate legal entity and therefore the trustee acts as legal owner of the fund’s assets on behalf of the investors. Since the Unit Trust does not have legal personality, it cannot enter into contracts.

A separate management company is always required and managerial responsibility rests with the board of directors of the management company. This separate management company can also be used to manage other UCITS and AIFs. The trust deed is the primary legal document which constitutes the trust and it sets out the various rights and obligations of the trustee, the management company and the unit holders.

* SPV \- special purpose vehicle 

is a separate legal entity created by an organization. The SPV is a distinct company with its own assets and liabilities, as well as its own legal status. Usually, they are created for a specific objective, often to isolate financial risk.

* A forward contract, or forward, is a private, non-standardized agreement between two parties to buy or sell an asset at a specific price on a future date. The contract is a type of derivative instrument and can be used for hedging or speculative investment. OTC traded   
  * Forwards are oversought my self (less regulated   
* Futures are privately traded   
  * Are regulated by CFTC  
  * Futures contracts settle prices daily until the end of the contract, while forward contracts settle at the end of the agreement.  
  * Forward contracts have more counterparty risk than futures contracts  
* IMR 

An IMR is a comprehensive evaluation of the performance and strategies used in managing investments. It is conducted periodically to assess how well the investment portfolio aligns with the client's objectives and mandate

* Mandate

An investment mandate is an official set of guidelines or instructions given by a client (such as an individual, institution, or fund) to an investment manager on how to manage their investments.  
\>Components: It typically includes the objectives, strategies, asset allocation, risk tolerance, and any restrictions or specific criteria that must be followed.

### Regulatory Bodies: 

**UK:** 

- Financial Conduct authority (FCA)   
  -  The FCA oversees the regulation of derivatives markets in the UK, ensuring that these markets operate fairly and protect investors. It enforces rules on derivatives trading, clearing, and reporting.  
    - oversees the regulation of clearinghouses  
- Prudential regulatory authority (PRA)   
  - PRA primarily focuses on the prudential regulation of financial institutions, it also plays a role in ensuring the stability of firms engaged in derivatives trading.  
- BOE  
  - responsibility for supervising CCPs

**EU**:

- ESMA   
  - ESMA is responsible for the regulation and oversight of derivatives markets within the EU. It implements the European Market Infrastructure Regulation (EMIR), which sets out requirements for OTC derivatives, central counterparties (CCPs), and trade repositories to reduce systemic risk.  
    -  responsible for the regulation and oversight of CCPs  
- NCA  
  - National Competent Authorities (NCAs): Each EU member state has its own NCA (e.g., BaFin in Germany, AMF in France) that works in coordination with ESMA to supervise derivatives markets within their respective jurisdictions.  
    - supervise CCPs 

**USA**: 

- SEC \- securities exchange commission   
  -  regulates securities-based derivatives, such as options and security-based swaps. It works alongside the CFTC to oversee the broader derivatives market.  
    -  oversees CCPs that clear securities and securities-based derivatives. It ensures these entities adhere to regulatory requirements   
- FINRA   
- **CFTC** \- Commodity Futures Trading Commission, The CFTC regulates the US derivatives markets, including futures, swaps, and certain kinds of options.  
  - The CFTC is the primary regulator of derivatives markets in the USA, including futures, swaps, and certain types of options. It enforces regulations to ensure transparency, integrity, and protection against market abuse in derivatives trading.  
    - egulates CCPs that clear derivatives contracts, ensuring they meet stringent risk management

* CPMI- Committee on Payments and Market Infrastructures (CPMI): The CPMI, part of the Bank for International Settlements (BIS), sets international standards for payment, clearing, and settlement systems, including CCPs. It works to enhance the safety and efficiency of these systems globally.  
* International Organization of Securities Commissions (IOSCO): IOSCO collaborates with CPMI to develop and promote implementation of global standards for CCPs. Their joint principles, known as the CPMI-IOSCO Principles for Financial Market Infrastructures (PFMI), provide a framework for robust and resilient CCP operations.  
* EMIR

eu market infrustructure regulation lays down rules on OTC dervivs and CCP, trade repositories 

\>\>\>International Organization of Securities Commissions (IOSCO): IOSCO is an international body that brings together securities regulators from around the world to develop, implement, and promote adherence to internationally recognized standards for securities regulation.

#### Risk: 

- Var, value at risk, how much of the portfolio can be whipped out in one day. 

#### **Other** 

* ISDA 

An ISDA contract, or International Swaps and Derivatives Association Master Agreement, is a standardized contract for over-the-counter (OTC) derivatives transactions between two parties

* CSA: 

A credit support annex (CSA) is a document that defines the terms for the provision of collateral by the parties in derivatives transactions.

## **\*Strategies** 

* Options strategy (using theta, time of life of the option)   
* Shorts make relatively lower returns than longs.   
  * In a factor neutral portfolio (usd neutral portfolio etc).   
  * Especially considering the setup of a long/short desk.   
* risk-arbitrage (i.e., special situations) \- 

example in instructure being acquired and the price that was set

* Mean reversion strategy 

A mean reversion strategy is a trading approach that takes advantage of the tendency of financial assets to revert to their average price over time. The strategy involves identifying assets that are overvalued or undervalued and then taking positions based on the expectation that they will return to their average price. The goal is to profit from the price of the asset returning to more normal levels

* Alpha capture strategy 

Any strategy that has a system which should prefer longer-term bets, in order to move in while the market price response to new information is slow, and when there is still alpha to be extracted once the idea is disclosed.

* Dividend discount model (AKA Gordons model), DDM \- another variation is the GGM (constant growth model), 

Commonly used to calculate the intrinsic value of a stock based on the cashflows discounted against the rate and the rate of growth. 

* Factor investing 

 the strategy of targeting securities with specific characteristics such as value, quality, momentum, size, and minimum volatility

* Merger arbitrage, 

An investment strategy that seeks to profit from the price discrepancies that occur before or after a merger or acquisition.

* Fixed income \- event driven:   
  * Economic data release (ie changes in bank rates)   
  * Merger arbitrage (buying bonds of company being aquired and selling the acquirer bonds, getting profits in credit spreads)   
  * Distressed debt investing (investing with hope it will recover)   
  * Credit events (ie downgrades and upgrades)   
* Fixed income \- relative value   
  * Complex  
* Dispersion trading

 is non-directional, meaning the trade does not inherently care if the market goes up or down, rather than what happens between implied and realized correlations. \*\* Dispersion trading tries to profit from the difference between stock and index correlation that is priced in the market today and what it will eventually end up being

* **Cyclical asset allocation overlays** refer to investment strategies that adjust asset allocations based on the economic or market cycle. These overlays are designed to enhance returns or manage risk by dynamically shifting investments in response to changing economic conditions or market trends.   
* Delta one strategy

Delta One Strategy refers to a type of trading strategy involving financial instruments that have a delta value of 1, or very close to 1\. In financial markets, "delta" measures the sensitivity of an asset's price to changes in the price of an underlying asset. A delta of 1 indicates that the price of the instrument moves in perfect harmony with the underlying asset.  
	A Delta One Strategy involves trading financial products that move in direct proportion to the price of an underlying asset, such as equity futures or ETFs, offering straightforward and predictable exposure.

Example:

- 10m USD singel name stock (means without hedge).   
  - Spotting a high correlation future contract with smae underlying and its trading at discount (sells at a premium)   
    - Can be other instrument than future (ie for a sector, it can be etf). 

## **\*Trading** 

* Client flow 

Simply providing liquidity through different relationships with clients as asset managers, hedge fund (is a big portion of each traders profit)

* prop trading

Idea trading, trading on the research of markets and taking hedged risk to achieve alpha. 

* Gap events in trading:

Gaps are spaces on a chart that emerge when the price of the financial instrument significantly changes with little or no trading in between. Gaps can occur unexpectedly as the perceived value of the investment changes due to underlying fundamental or technical factors, such as an earnings disappointment.

* optimal liquidation model

Optimal Portfolio Liquidation is essentially aiming at minimizing the combination of risk and transaction costs arising from permanent, temporary market impact and random price fluctuation. As an example, assuming that a financial institute has a large number of stocks that they want to sell within a given time frame

* Ex-post trade error: 

Ex-post error in trading refers to the difference between the actual realized return of a trade or portfolio and the expected return that was projected before the trade, often used to assess the accuracy of forecasts or models. (also used in trading cost analysis). 

* Ex ante tracking error (ante \- means before)

Ex ante tracking error is the predicted or expected deviation between the returns of a portfolio and its benchmark, based on forecasted risks. It estimates future performance differences

* Moving average:   
  * Golden Cross (Bullish Signal):  
    When the 50-day moving average crosses above the 100-day moving average, it is called a "Golden Cross." This suggests that the market may be entering an upward trend, as the shorter-term average (50-day) is starting to rise faster than the longer-term average (100-day). It is often seen as a bullish signal, indicating potential buying opportunities.  
  * Death Cross (Bearish Signal):  
    When the 50-day moving average crosses below the 100-day moving average, it is called a "Death Cross." This suggests that the market might be entering a downward trend, as the shorter-term average is falling below the longer-term average. It is considered a bearish signal and could indicate potential selling opportunities.

![][image2]

![][image3]

* For Long-Term Trends: Index-based analysis may be more effective, as it gives you a clearer picture of the broader market.  
  * For Sector Rotation: Use sector-based analysis to capitalize on sector-wide trends.  
  * For Short-Term and Active Traders: Focus on individual securities for precise buy/sell signals based on moving averages.  
  *   
* The Hull Moving Average (**HMA**) is a type of moving average designed to reduce lag and improve the responsiveness of traditional moving averages  
* Multicast networking is a method of transmitting data to multiple receivers simultaneously in a network. Unlike unicast (one-to-one) or broadcast (one-to-all), multicast allows data to be sent to a specific group of devices (one-to-many) efficiently.  
  * often used to efficiently distribute real-time market data to multiple trading systems, applications, and stakeholders  
    * Real-Time Market Data Distribution  
    * Low-Latency Trading  
    * Event-Driven Strategies  
* Delta trading \- 

Delta hedging is a trading strategy that involves options. Traders use it to hedge the directional risk associated with changes in the price of the underlying asset by using options. This is usually done by buying or selling options and offsetting the risk by buying or selling an equal amount of stock or ETF shares.

* One delta trading strategy   
  * Delta one trading involves the use of derivatives with a delta of one. Delta one products track the price movements of their underlying assets closely. Delta one trading strategies include synthetic assembly, dividend trading, and equity index arbitrage.  
  * Generally Delta one products are financial derivatives that have no optionality and as such have a delta of (or very close to) one – meaning that for a given instantaneous move in the price of the underlying asset there is expected to be an identical move in the price of the derivative.  
* unit impulse \- helps identify shocks or rapid movements in the market 

In mathematical analysis, the Dirac delta function, also known as the unit impulse, is a generalized function on the real numbers, whose value is zero everywhere except at zero, and whose integral over the entire real line is equal to one. 

* Block Trades: 

Sometimes, large trades are executed as “block trades,” where they are negotiated privately and then reported to the market. These trades might be executed at a price that does not immediately affect the prevailing market price.

* Smart order routing \-

 basically order execution at best possible price (commonly across exchanges and across brokers) to save money. 

* Contrary to block trades \- Order splitting 

Has a purpose of minimizin market price impact 

* Dark pool (can negotiate prices, its anonymous) 

Private Trading Venues: Dark pools are private trading platforms where large trades can be executed away from public exchanges. This allows traders to buy or sell large quantities without revealing their intentions or impacting the market price significantly.  
\>\>\> can use darkpools through broker too

* Attaching your order to a large market order to hide it as part of a larger trade is generally referred to as "order slicing"  
  * Iceberg orders are a specific type of order slicing where only a small portion of the total order size is visible to the market at any given time.  
  * Order slicing involves breaking down a large order into smaller chunks and executing them in a way that conceals the full size of the original order.  
* Hidden Orders: 

Iceberg orders display only a small portion of the total order size at any given time. This allows traders to execute large orders without revealing the full size of the order, thereby reducing market impact.

* Price discovery can happen through talking to the market and seeing the offers, to help understand where the market is going and what is actually worth a higher price.   
* Crossing Networks:

*Internal Matching*: Some institutions use crossing networks to match buy and sell orders internally without executing them on public exchanges.

* Stealth trading tactics:  
  * Strategic timing \- executing specifically when the market volume is low or using algo strategies to avoid high-impact periods   
  * Price shading \- Adjusting the order price slightly to avoid detection or to blend with prevailing market conditions.  
* Smart order routing (SOR)

is an automated process that uses algorithms to direct orders to the best trading venue to optimize trade execution. (common feature of EMS). 

* Low latency: 

Low latency trading in financial markets is the practice of leveraging millisecond advantages in network speed and latency to get information quicker than other traders.

EMSX (Execution Management System X)

EMSX is Bloomberg's multi-asset, multi-broker execution management system (EMS). It allows traders to route orders to brokers, manage order workflows, and access pre- and post-trade analytics. EMSX integrates with Bloomberg's comprehensive market data, analytics, and trading tools, providing traders with a powerful platform for executing trades efficiently. Key features include:

* **Order Routing**: Direct orders to multiple brokers from a single interface.  
* **Workflow Management**: Manage and monitor order execution workflows.  
* **Analytics**: Access real-time and historical data for pre-trade and post-trade analysis.  
* **Integration**: Seamless integration with Bloomberg’s market data and analytics tools.

Examples: Maketaxess, FXall, tradeweb, liquidnet (higher fees than tradeweb), yieldbroker (bonds alone, was acquired by tradeweb). 

* EMS to manage large volumes of data to support fixed income trading is where the value begins to surface. The EMS can aggregate fragmented sources of liquidity and price in real time and align them with orders to help identify when to trade, how it should price, and where it should trade. These insights are captured, maintained, and combined with historical trading activity, which produces a robust pre-trade decision support tool that can ultimately be leveraged to drive automation. 

TSOX (TradeSmart Order Execution)

TSOX is a component of Bloomberg's trade order management systems designed for buy-side traders. It provides advanced order execution and management capabilities, integrating seamlessly with the wider Bloomberg ecosystem. TSOX helps traders optimize execution strategies, reduce transaction costs, and ensure compliance with regulatory requirements. Key features include:

* **Order Management**: Comprehensive tools for order creation, modification, and execution.  
* **Execution Strategies**: Advanced algorithms and analytics to optimize trade execution.  
* **Compliance**: Tools to ensure regulatory compliance and reporting.  
* **Integration**: Works within Bloomberg’s suite of trading and data tools for a unified experience.

FXEM (Foreign Exchange Execution Management)

FXEM is Bloomberg’s execution management system specifically for foreign exchange (FX) trading. It provides a robust platform for managing FX orders, accessing liquidity, and executing trades. FXEM integrates with Bloomberg’s FX data and analytics, offering traders comprehensive tools for efficient FX trading. Key features include:

* **Order Execution**: Manage and execute FX trades efficiently.  
* **Liquidity Access**: Access to deep liquidity pools and multiple FX trading venues.  
* **Analytics**: Real-time and historical analytics to inform trading decisions.  
* **Integration**: Seamlessly connects with Bloomberg’s FX data and analytics for informed trading.

In summary, EMSX, TSOX, and FXEM are Bloomberg’s specialized execution management systems tailored for different asset classes and trading needs. EMSX caters to multi-asset, multi-broker execution; TSOX focuses on buy-side order management and execution optimization; and FXEM is dedicated to efficient FX trading. Each system integrates with Bloomberg’s comprehensive market data and analytics to provide a robust trading environment.

* Trade Capture and Reporting Systems:

These systems capture and record trade data from various sources, including trading platforms, exchanges, and counterparties. They consolidate trade data, perform validation checks, and generate reports for regulatory compliance, audit trails, and internal analysis. Examples include Traiana, Fidessa, and MarkitSERV.

* Risk Management Systems: 

Risk management systems assess and manage trading risks, including market risk, credit risk, liquidity risk, and operational risk. They provide tools for measuring risk exposures, setting risk limits, stress testing, and scenario analysis to ensure the stability and resilience of trading operations. Examples include **Murex, Calypso,** and **AlgoTrader**.

* Execution Management Systems (EMS): 

TEMSs are specialized platforms designed to optimize trade execution by providing access to multiple liquidity sources, algorithms, and trading venues. They offer real-time market data, analytics, and trading tools to help traders make informed decisions and achieve best execution. Examples include TradingScreen, Portware, and Liquidnet. Flextrade

* Electronic Trading Platforms: 

These platforms facilitate the execution of trades electronically across various asset classes, including stocks, bonds, currencies, and derivatives. Examples include Bloomberg Terminal, Reuters Eikon, and electronic communication networks (ECNs) like Instinet and BATS.

* Marketaxess and tradeweb 

Mainly electronic trading platforms 

* Order Management Systems (OMS):

OMSs are software platforms used by traders to manage and execute orders across multiple trading venues. They provide functionalities for order entry, routing, execution, and monitoring, as well as integration with trading algorithms and compliance systems. Examples include Charles River IMS, Eze OMS, and FlexTrade.

* RFQ

Get an overview of Request for Quotes (RFQ), which is a way for traders to get electronic quotes on multi-leg options strategies.

* Conditional coverage 

The cc function performs the conditional coverage mixed test, also known as Christoffersen's interval forecasts method. 'Mixed' means that it combines a frequency and an independence test. The frequency test is Kupiec's proportion of failures test, implemented by the pof function. All part of VAR: 

- Christoffersen’s Test for Independence  
- Kupiec’s Proportion of Failures (POF) Test  
- Conditional Coverage Test

### **Trading strategies:** 

![][image4]  
Good reading \- [link](https://blog.quantinsti.com/systematic-trading/) with python code 

| Challenges | Risk Management Strategies |
| :---: | :---: |
| Data Quality **and** Integrity | Data validation and cleansing before analysis. Regular monitoring and adjustment of data sources. |
| Overfitting and Data Snooping | Rigorous backtesting with out-of-sample data. Use cross-validation techniques. Avoid excessively complex models. |
| Market Impact and Liquidity Issues | Implement trading algorithms that consider market impact. Avoid large orders that can move the market. |
| Technological Failures and Glitches | Robust infrastructure, redundancy, and disaster recovery plans. Continuous monitoring of trading systems. |
| Model Drift and Changing Market Dynamics | Regularly update and adapt strategies to evolving market conditions. Re-optimize when necessary. |
| Regulatory and Compliance Challenges | Adhere to legal and regulatory requirements. Work closely with compliance teams. |
| Psychological Biases | Implement trading rules to minimise emotional decision-making. Stick to the strategy's rules. |
| Execution Slippage | Use algorithms with intelligent order routing and execution. Be aware of slippage and minimise it. |
| Black Swan Events | Diversification and risk-limiting strategies. Options for hedging extreme market moves. |
| Data Delays and Latency | Use real-time data sources and minimise latency in trading systems. |
| High-Frequency Trading Competition | Focus on niche markets or unique strategies. Consider low-latency infrastructure if necessary. |

* Overfitting in backtesting refers to the process where a trading strategy is overly optimized to fit historical data, resulting in a model that captures noise or random fluctuations rather than genuine patterns. This creates the illusion of high performance on past data but usually fails when applied to new, unseen data.   
* Idiosyncratic risk

(Inherent) risk that affects a very small number of assets. This is sometimes referred to as "unsystematic risk".

* Idiosyncratic risk (individual institution or asset risk not aimed at hitting the market as a whole).   
* Walk forward analysis

Walk-forward analysis is a robust method used in quantitative trading to evaluate the performance and robustness of trading strategies. It involves the following steps:

* K nearest: 

 Kth Nearest Neighbours Algorithm (KNN)?  
The K-Nearest Neighbors algorithm can be used to create a trading indicator by treating it as a classification problem. The idea is to input various technical indicators or trading features as the independent variables (X), and the future price movement as the target variable (Y) that needs to be predicted.

In general the steps involved might be as follows:-

1\) Calculate the values of the technical indicators or features you want to use over the lookback period. Common examples are moving averages, RSI, volume, etc. These form the feature matrix X. The target variable Y is your price series

2\) Split the data into training and test sets.  
Train the KNN model on the training data, using the feature matrix X as input and labeled price data Y as target.

3\) Make predictions on the test set using the trained KNN model. The predictions will be buy/sell/hold signals.

4\) These predictions can then be used as a trading indicator, overlaid on a price chart to visualize potential entry/exit points.

### Systematic trading: 

* Signals: 

Systematic trading signals are predefined criteria or algorithms used to generate buy, sell, or hold recommendations for trading assets. These signals are based on quantitative models and rules rather than subjective judgment, aiming to create consistent trading strategies.

* Signal generation:   
* Such as Moving Averages (MA), Relative Strength Index (RSI), Moving Average Convergence Divergence (MACD), Bollinger Bands, mean reversion   
* Moving Average Crossover:  
  * Signal: Buy when a short-term moving average crosses above a long-term moving average; sell when the short-term moving average crosses below the long-term moving average.  
* Relative Strength Index (RSI) Overbought/Oversold:  
  * Signal: Buy when RSI falls below 30 (oversold) and sell when RSI rises above 70 (overbought).  
* MACD Signal Line Crossover:  
  * Signal: Buy when the MACD line crosses above the signal line; sell when the MACD line crosses below the signal line.  
* Backesting the signals agains underlying security performanc is important   
  * Would allow to access which indicator was right most of the time   
    * With more complex machine learning you can choose to trade a similar scenario from backtest with higher probability of it being correct.   
* PCA: 

**Principal Component Analysis (PCA)** is a statistical technique used to analyze and simplify the structure of high-dimensional data by transforming it into a set of orthogonal (uncorrelated) components. When applied to signals, PCA can be useful in various contexts such as signal processing, data compression, and noise reduction

### Techniques and orders:

- Limit Order: 

A Limit order is an order to buy or sell at a specified price or better. The Limit order ensures that if the order fills, it will not fill at a price less favorable than your limit price, but it does not guarantee a fill.

- Exchange: ICE, CME, Eurex,  
- Stop limit: 

A Stop-Limit order is an instruction to submit a buy or sell limit order when the user-specified stop trigger price is attained or penetrated. The order has two basic components: the stop price and the limit price. When a trade has occurred at or through the stop price, the order becomes executable and enters the market as a limit order, which is an order to buy or sell at a specified price or better.

- Ease of movement indicator: 

A technical momentum indicator that can help illustrate the relationship between the rate of an asset’s price change and its volume. This indicator attempts to identify the amount of volume required to move prices. Generally a value greater than zero is an indication that the stock is being accumulated (bought) and negative values are used to signal increased selling pressure. A high positive value appears when prices move upward on low volume. Strong negative numbers indicate that price is moving downward on low volume.

- Klinger volume escalator 	

The Klinger oscillator was developed by Stephen Klinger to determine the long-term trend of money flow while remaining sensitive enough to detect short-term fluctuations. 

- Odd lot orders

An odd lot order to OPEN a new position may only be sent to NYSE or Amex as part of a basket order or as a market-on-close (MOC) order. IB prohibits odd-lot opening orders from being routed to NYSE Arca.

#### Algo execution types: 

- Time Weighted Average Price (TWAP) 

This algorithmic strategy will break an order up into many equal parts and execute them during the trading day, normally at five-minute intervals. One potential issue with a TWAP order is that it doesn’t take into account that the volume traded is often greater at the beginning and end of the day.

- Volume Weighted Average Price (VWAP)	

A VWAP trade execution algorithm estimates the average volume traded for each five-minute interval and the order based on historical trading information. Its goal is to split the order into smaller pieces based on an average weighted volume. One challenge with VWAP is that the historical averages used may not correspond to the activity on that specific day. 

- In short, **Implementation Shortfall** seeks to optimize execution by dynamically balancing speed and market impact, aiming for a better overall execution cost compared to fixed strategies like VWAP or TWAP.  
  - aims to minimize the difference between the decision price (the price at which a trade is planned) and the final execution price. It's commonly used to optimize execution by reducing costs related to market impact and timing.

- Percent of Value (PoV)

POV addresses the VWAP issue of relying on historical averages by using actual volume during the trading day. It calculates the smaller blocks based on the percentage of participation in the market. The POV trade execution algorithm also avoids excessive impact on market pricing.

- Latency in contact of api data retrieval: 

In the context of connecting to an API for large-scale data retrieval, latency refers to the time delay between requesting data from the API and receiving the data. Low latency is crucial for applications that require timely and up-to-date information, such as real-time trading systems, financial analytics, and high-frequency trading.

###### 

###### *Software and hardware:*

- Financial xchange connectivity

| Main concepts  | Main functions  |
| :---- | :---- |
| **Network Infrastructure**: High-speed, reliable network connections that link trading firms and exchanges. This often includes fiber optic cables and wireless connections to minimize latency. **Trading Platforms**: Software systems that enable traders to interact with the exchange, place orders, and manage their trading activities. **API Integration**: Application Programming Interfaces (APIs) that allow trading systems to communicate with the exchange’s systems, facilitating automated trading and data exchange. **Data Feeds**: Real-time data streams that provide market data, such as prices, volumes, and other relevant information from the exchange to the traders. **Security Systems**: Protocols and technologies to ensure the secure transmission of data and protect against cyber threats and unauthorized access.  | **Order Execution**: Enabling the submission, modification, and cancellation of buy and sell orders on the exchange. This ensures that trades are executed promptly and accurately. **Market Data Distribution**: Providing real-time access to market data, including price quotes, trade volumes, and other financial metrics. This data is essential for making informed trading decisions. **Latency Management**: Minimizing the time delay between order submission and execution, which is crucial for high-frequency trading strategies. **Risk Management**: Implementing systems to monitor and manage the risk associated with trading activities, ensuring compliance with regulatory requirements and internal policies. **Connectivity Monitoring and Maintenance**: Regularly monitoring the connectivity infrastructure to ensure it is functioning correctly and efficiently, and performing maintenance to prevent outages or issues.  |

Practical Applications:  
**High-Frequency Trading (HFT):** Leveraging low-latency connections to execute large volumes of trades at high speeds based on real-time market data.

**Algorithmic Trading:** Using automated trading algorithms that rely on direct market access and real-time data to execute trades based on predefined criteria.

**Market Making:** Providing liquidity to the markets by continuously placing buy and sell orders, facilitated by robust and reliable exchange connectivity.

**Risk and Compliance Monitoring**: Ensuring that all trading activities comply with regulatory standards and internal risk management policies through real-time monitoring and reporting.

* Medium-Frequency Trading (MFT): Takes a few minutes to a day to place the trade, and hence, is slower than high-frequency trading

##### **FIX connectivity protocol** 

Benefits/applications

* Order Routing and Execution: Ensuring fast, reliable communication between trading systems and exchanges or brokers.  
* Direct Market Access (DMA): Allowing traders to directly send orders to exchanges or liquidity pools.  
* Market Making: Providing real-time quote streams and processing orders efficiently.  
* Cross-Asset Trading: FIX supports equities, derivatives, FX, etc., making it versatile for multi-asset strategies.  
* Post-Trade Reporting: Ensuring timely and accurate trade confirmations and settlements.

Key data:

**FIX Engine**: The FIX engine is the software that implements the FIX protocol. Make sure your FIX engine is correctly installed and configured.  
**Session Configuration**: Ensure the configuration settings (e.g., SenderCompID, TargetCompID, FIX version) match between you and the counterparty (broker, exchange).  
**Message Format**: Verify that FIX messages (e.g., `NewOrderSingle`, `ExecutionReport`) conform to the correct version of the protocol, such as FIX 4.2 or FIX 4.4.  
**Network Connectivity**: Ensure there is a stable network connection between your system and the counterparty.  
\> In FIX Protocol, a "**tag**" refers to a key-value pair used to represent specific pieces of trading information. Each tag has a unique number (e.g., 35=OrderType) and carries information about orders, trades, prices, or other data.

* Example: `Tag 35` represents the message type, such as an order or execution report.

How to cross check: 

* Ensure message formats are correct and all required fields are included.  
* Synchronize sequence numbers and check logs for rejects or errors.  
* Confirm session settings (like Start/End Times, Heartbeat).  
* Validate connectivity and authentication between the FIX client and the broker.

###### *Common issues* 

* **Invalid or Missing Fields**: Ensure that all required fields are included in each FIX message. Missing fields, incorrect field types, or invalid tag values can lead to message rejection.  
  * Example: Tag 35 (MsgType) or Tag 55 (Symbol) are mandatory for certain messages like `NewOrderSingle`.  
* **Session Timeouts/Disconnections**:  
  * Ensure the **Heartbeat (Tag 108\)** is configured properly to maintain the connection.  
  * Set appropriate **Session Start/End Times** (Tags 52, 35=A) for logon messages.  
* **Sequence Number Issues**:  
  * FIX messages include sequence numbers (Tags 34, 43\) to ensure messages are received in order. If sequence numbers are out of sync, you might experience rejections.  
  * To fix this, send a **Resend Request (MsgType 2\)** or use **Gap Fill** techniques.  
* **Logon Failures**:  
  * Double-check **Logon (MsgType A)** message details like the SenderCompID (Tag 49\) and TargetCompID (Tag 56).  
  * Make sure the encryption method (Tag 98\) and password (Tag 96\) are correctly configured.  
* **Rejects**:  
  * If your message gets rejected, a **Reject (MsgType 3\)** message is sent by the counterparty with a reason code. Check **Tag 45 (RefSeqNum)** and **Tag 58 (Text)** to identify the reason.

###### *Issue resolution* 

1. Check Message Logs  
* Examine the FIX engine logs for detailed information on errors or rejections.  
* Look for fields like **MsgSeqNum (Tag 34\)**, **MsgType (Tag 35\)**, and **RejectReason (Tag 58\)** in the logs.  
2. Validate Message Format  
* Use a FIX message parser to validate the structure and field values of your outgoing and incoming messages.  
* Check the required tags in the message type being used (e.g., `NewOrderSingle` requires `ClOrdID (Tag 11)`, `Symbol (Tag 55)`, etc.).  
3. Synchronize Sequence Numbers  
* Ensure that the **sequence numbers** (Tag 34\) between you and your counterparty are properly synchronized. If there's a mismatch:  
  * **Request a sequence reset**: You can do this by sending a **Sequence Reset (MsgType 4\)** message or negotiating with the counterparty to reset the session.  
  * Send a **Resend Request (MsgType 2\)** to retrieve missed messages.  
4. Ensure Network Connectivity  
* Verify that there are no network issues between your system and the counterparty (latency, packet loss, etc.).  
* Make sure ports and firewalls are properly configured to allow FIX traffic.  
5. Session Settings  
* Confirm that session parameters like **Start Time** and **End Time**, and session time zone are aligned with your trading counterparty. FIX sessions typically have defined time windows, and communication outside of those times might be rejected.  
6. Authenticate Properly  
* Confirm that you are using the correct **SenderCompID** and **TargetCompID**.  
* Ensure you’re complying with any additional authentication mechanisms required by your broker or exchange.

Best Practices for FIX Protocol

* Monitoring: Continuously monitor FIX connections with tools or FIX engines that support real-time logging and message parsing.  
* FIX Version Alignment: Ensure both parties are using the same version of the FIX protocol, like FIX 4.2 or 4.4. Some fields are version-dependent.  
* Retries: Implement retry logic in case of disconnections or message failures. FIX allows for retransmission of messages if they were not received.  
* Latency: Minimize network latency, as it can directly affect order execution times in high-frequency trading.

###### *FIX onboarding:* 

* Gather necessary details from the client, such as:  
  * Company name  
  * Contact information  
  * FIX credentials (SenderCompID, TargetCompID)  
  * Technical contact details  
    * And contact number 

###### *Configuration Setup*

* Create a configuration file for the client that specifies connection settings. This includes:  
  * `BeginString`: Version of FIX (e.g., `FIX.4.2`)  
  * `SenderCompID`: Unique identifier for the client  
  * `TargetCompID`: Identifier for the server  
  * `SocketConnectHost`: Hostname or IP address of the FIX server  
  * `SocketConnectPort`: Port number for the FIX connection

###### *Network routing:* 

In the context of FIX (Financial Information Exchange) connectivity protocols, network routing refers to the process of directing FIX messages between participants (such as brokers, exchanges, and trading platforms) across a network. Proper routing ensures that FIX messages reach the intended recipient efficiently, even in complex trading environments. Key elements include managing multiple session connections, using FIX gateways for message translation and forwarding, and ensuring low-latency communication. Network routing in FIX protocols ensures secure, reliable, and real-time data flow between trading entities.

##### Example of execution mechanics; equity

* Scenario: A fund manager wants to sell 100,000 shares of Company XYZ without moving the market price.  
  * Choose Algorithm: The manager selects a VWAP algorithm.  
  * Input Parameters: They set parameters such as the start time, end time, and maximum acceptable market impact.  
  * Market Data: The algorithm continuously analyzes real-time market data.  
  * Execution Strategy: It places smaller orders during high-volume periods and adjusts the strategy based on market conditions.  
  * Monitor Execution: The manager monitors the execution metrics and receives periodic updates on the algorithm's performance.  
  * Post-Trade Analysis: After execution, they analyze the results, comparing the executed price to the VWAP benchmark to assess performance.

#### **Other**

* Execution engines: 

1\. FlexTrade  
A highly customizable execution management system (EMS) that integrates advanced execution algorithms, smart order routing (SOR), and risk management tools.  
Widely used by institutional traders, hedge funds, and asset managers across asset classes.  
2\. Bloomberg EMSX  
A comprehensive execution management system within the Bloomberg Terminal, providing access to multi-asset trading, smart order routing, and customizable execution algorithms.  
Popular with asset managers and hedge funds that use Bloomberg for market data and analytics.  
3\. Goldman Sachs REDI  
A multi-asset class execution platform offering advanced algorithms, smart order routing, and connectivity to various liquidity pools.  
Used by both hedge funds and asset managers for equities, futures, options, and FX.  
4\. Portware (FactSet)  
A high-performance execution management system designed for global asset managers and hedge funds. It supports algorithmic execution, SOR, and is integrated with data and risk analytics.  
Known for its flexibility and integration with various market data providers.  
5\. ITG Triton (now Virtu Triton)  
An execution management platform offering algorithmic trading, SOR, and pre/post-trade analytics. Acquired by Virtu Financial, it's used by hedge funds and asset managers for equities and derivatives trading.  
6\. Liquidnet  
A platform primarily focused on block trading for institutional investors, offering advanced execution tools and liquidity access.  
Popular for large order executions among asset managers and hedge funds looking for minimal market impact.

## **\*Math**

* Gaussian Processes \-[link](https://jonathan-hui.medium.com/bayesian-linear-regression-gaussian-process-with-normal-distribution-e686f7846ad1)

a Gaussian process is a stochastic process defined over a continuum of values (i.e., an uncountably large set of values).

* Bayesian 

Bayesian requires constructing a prior distribution (here via functions directly rather than via parameters) and updating this distribution by conditioning the data.

* Bayesian statistics, 

Bayesian statistics, which involve updating the probability estimate for a hypothesis as more evidence or information becomes available.

* W in math \- complex number   
* Martingales \- can be used in machine learning for modelling. 

In probability theory, a martingale is a sequence of random variables for which, at a particular time, the conditional expectation of the next value in the sequence is equal to the present value, regardless of all prior values

* In the context of finance and probability theory, a martingale is a stochastic process that represents a fair game. A fair game is one where the expected value of the future payoff, given all available information up to the current time, is equal to the current value of the process. In other words, a martingale represents a process in which there is no inherent bias or predictability in the future outcomes.This property essentially says that the expected value of the next time step's value, given all the information up to the current time, is equal to the current value.  
* Delta: 

Delta measures the rate of change of the price of a derivative (or portfolio) relative to the change in the price of the underlying asset.

* Lambda \- 

In options trading the Greek letter assigned to a variable that tells the ratio of how much leverage an option is providing as the price of that option changes. This measure is also referred to as the leverage factor, or in some countries, effective gearing.

* gaussian mixture model (GMM)

is a statistical tool used to describe a set of data points that come from multiple underlying groups or clusters.

* Gamma

Gamma represents the rate of change between an option's Delta and the underlying asset's price. Higher Gamma values indicate that the Delta could change dramatically with even very small price changes in the underlying stock or fund

* Modular Arithmetic  
  * For ewxample 17 mod 5 (17/5 \=3, leaving 17 \-15 \= 2\)  
    * Hence 17 mod 5 \= 2  
* Integer \- In summary, integers are the set of numbers that can be written without a fractional or decimal component, and they include zero, positive numbers, and negative numbers.

Integration is the inverse of differentiation of algebraic and trigonometric expressions involving brackets and powers. This can solve differential equations and evaluate definite integrals.  
Integration is the inverse of differentiation of algebraic and trigonometric expressions involving brackets and powers. This can solve differential equations and evaluate definite integrals. (the power a of trend is tested). 

* CAPM, 

Only assumes beta has the impact, assuming time constrain, investor behaviour and that market are efficient. 

* Fama-French Five-Factor Model (CAPM alternative)

The Fama-French Five-Factor Model is an advanced version of the classic Capital Asset Pricing Model (CAPM) and Fama-French Three-Factor Model, used to explain stock returns. It includes five factors that are believed to drive a stock's performance:   
\>In essence, the Five-Factor Model expands on previous models by adding profitability and investment factors to better explain why some stocks perform better than others. By considering these five factors, investors can gain a more comprehensive understanding of the sources of stock returns.

* Fama-French Three-Factor Model simply considers less factors.   
* Elliot waves 

Elliott Wave Theory is a technical analysis tool used to predict future price movements in financial markets by identifying recurring wave patterns.  
\>\> including impulsive, corrective waves (basic), followed by trend following, fractorals and market psuchology

* ATP, arbitrage pricing theorem (alternative to CAPM)

Description: APT is a multi-factor model that explains asset returns based on multiple macroeconomic factors or theoretical market indices.

Multiple Risk Factors: Unlike CAPM, which uses a single market risk factor (beta), APT considers multiple factors such as inflation, interest rates, and industrial production.

* Markov chain

A Markov chain is a mathematical system that experiences transitions from one state to another according to certain probabilistic rules. It's used to model various random processes where the future state depends only on the current state and not on the sequence of events that preceded it. 

* Itos lemma 

Ito's Lemma is a fundamental result in stochastic calculus, particularly used in the context of financial mathematics and the modeling of random processes. It provides a way to find the differential of a function of a stochastic process, specifically when the process follows a type of continuous-time stochastic process known as a Brownian motion or Wiener process.  
\>\>\>more accurate for short-term predictions.   
\>\>\>helps define the evolution of stochastic processes through time. Tells us how to find the differential functions of a random process. 

* Brownian motions also known as Wiener process

In finance, Brownian motion is crucial for modeling the random behavior of asset prices and other financial variables

* drift diffusion process

The **Drift-Diffusion Process** is a mathematical model used to describe the random movement of particles under the influence of both a deterministic trend (drift) and random fluctuations (diffusion). This process is commonly applied in various fields, including physics, finance, and neuroscience.

* What is Model Drift? 

Model Drift (also known as model decay) refers to the degradation of a model's prediction power due to changes in the environment, and thus the relationships between variables.

##### **Types of statistics**

**Empirical Bayesians** use data to estimate prior parameters, then proceed with Bayesian inference.  
**Full Bayesians** fully embrace prior knowledge and update it with data using Bayes’ theorem.  
**Naive Frequentists** rely strictly on data and sampling distributions, ignoring any prior beliefs or information.  
**Naive Bayesians** apply a simplified Bayesian approach, particularly assuming feature independence in classification problems.  
: 

### **Machine learning/ predictive sequencing:** 

* CLI tools are command-line interface programs that allow users to interact with a computer system using text-based commands. They offer a powerful and efficient way to manage files, automate tasks, and interact with various software and services. Here are some popular and useful CLI tools:   
* 10 machine learning techniques for trading:

• Natural Language Processing  
• Support Vector Machines  
• Reinforcement Learning  
• Clustering Algorithms  
• Deep Learning (RNNs)  
• Anomaly Detection  
• Gradient Boosting  
• Neural Networks  
• Random Forests  
• Decision Trees

* Dynamic programming,  Reinforcement leanring \- adaptive learnin, dynamic programming  
* Data outliers: 

 An outlier is an observation that lies an abnormal distance from other values in a random sample from a population.  
\>\> by removing the outlier from data sets (ie for calculating covariance and correlation to make the data more accurate (discarding the outliers)

* Correlation (measures the strength and direction  of this relationship) \- aka pearson correlaiton coefficient (most common way of recording the correlatio that is linera 

Measured the linear relationships (strength and direction) between A and B.   
![][image5]

* Covariance measures (measures the degree of this relationship) 

Measures the extend to which two variables are linearly dependant or related.   
![][image6]

![][image7]

* #### **Non 0 linear correlation** 

Since there are no linear relationships that can be adequately recorded by the correlation and covariance methods . instead the new methods of calcucaltin this are

* Spearman's Rank Correlation Coefficient  
  * It measures the strength and direction of the monotonic relationship between two variables.  
*  Kendall's Tau  
  * A non-parametric test that measures the ordinal association between two measured quantities.  
*  Mutual Information (MI)  
  *   
* Distance correlation   
  * Measures both linear and non-linear associations between two random variables.  
  * A zero distance correlation implies independence, whereas a zero Pearson correlation does not necessarily imply independence.

* Autoregressive Integrated Moving Average (ARIMA) is used to predict future price movements in a linear fashion by analyzing past prices and identifying trends, seasonality, and noise.  
* Pair Trading (Cointegration) \- Identifying two assets that move together over time (cointegrated pairs), allowing traders to exploit deviations from this relationship. Ie coca cola and pepsi, visa and mastercard, microsoft and apple.

* **Copulas**:  
  Copulas are often used in finance to model non-linear dependency structures between assets. They allow for modeling tail dependencies, which is critical in portfolio management. For example, a **Gaussian copula** might capture normal market conditions, while a **Clayton copula** would capture the tail dependencies during a market crash. (generallly descrive some form of copula   
  * **Clayton Copula:**  
    * Tail Dependence: The Clayton copula has what is known as left-tail dependence. This means it is good at modeling scenarios where extreme low values (the left tail) of two variables tend to occur together. If one variable is very low, the Clayton copula predicts that the other variable is likely to be low as well.  
  * **Frank Copula:**  
    * Tail Dependence: The Frank copula, on the other hand, does not exhibit tail dependence in the same way. It doesn’t specifically model extreme values or tail behavior. The correlation structure it models is more uniform across different ranges of values.  
  * **The Gaussian copul**a (really irrelevant for dependence testing of related or relevant to datastrucutre dependence relationships)   
    * is a type of copula used to describe the dependence structure between random variables. It is based on the assumption that the variables are jointly normal (Gaussian) with some correlation structure.  
    * The Gaussian copula captures linear dependence between variables, meaning it models how changes in one variable are linearly related to changes in another.  
* **Distance Correlation**:  
  This can be applied to understand complex dependencies between assets that linear correlation might miss. Two assets might have weak linear correlation but strong non-linear dependence, especially in volatile markets.  
* **Mutual Information**:  
  Mutual information measures the total dependency between two assets, including non-linear dependencies. It can be used to detect hidden dependencies between stocks or between asset classes (like bonds and equities) that standard linear correlation measures fail to capture.  
* **GARCH Models**:  
  **Generalized Autoregressive Conditional Heteroskedasticity (GARCH)** models, widely used for modeling and forecasting stock volatility, incorporate non-linear relationships between asset returns and volatility. These models help understand how volatility clusters in periods of stress and calm, affecting the risk profile of a portfolio.  
  * **Stochastic volatility** refers to a model where volatility is random and changes over time, driven by its own random process. It captures the unpredictable nature of market volatility, often modeled using processes like **GARCH** or **Heston model**.  
* ARCH \- ARCH models are a popular class of volatility models that use observed values of returns or residuals as volatility shocks.  
* Note\>\>\> the correlation that was not there during predictable markets can show in a two sigma event or market crash,  and non linerar correlation models would help you predict these scenarios better (ie how are your defensive stocks reacting to a portfolio correlated closely during crisis). **Basically more exposed to systematic risk.**   
* In machine learning, **clustering** is an unsupervised technique that groups unlabeled data points into clusters based on their similarities. The goal is to discover categories and optimize them to determine where new data points belong. After clustering, a new column is added to the data set to indicate which group each data point belongs to.  
* **Predictive Models**: 

Uses features (e.g., historical prices, trading volume) to predict future price movements. Common algorithms include Random Forests, Gradient Boosting, and Neural Networks. \- machine learning for trading

* Random forests 

Random forest is a machine learning algorithm that creates an ensemble of multiple decision trees to reach a singular, more accurate prediction or result. \- [link](https://builtin.com/data-science/random-forest-algorithm)  
\>\>\> more useful when there are missing values to predict something in the security or health industries. 	

* Web scraping 

Yes, you can build Python code to extract specific information, like open roles, from multiple websites. This process is commonly known as **web scraping**. Web scraping involves retrieving and parsing the HTML of web pages to extract the desired data

* Tail dependence refers to how two variables behave in extreme situations—specifically, in the "tails" of their distributions (i.e., when they take on very high or very low values).

**Positive Tail Dependence**: If two variables show positive tail dependence, it means that when one variable takes on an extreme high value, the other variable is also likely to take on an extreme high value. Similarly, if one variable has an extreme low value, the other variable is also likely to be extremely low.

**Negative Tail Dependence:** If two variables show negative tail dependence, an extreme high value in one variable is likely to correspond with an extreme low value in the other variable.

* **Tensor analysis** is the mathematical framework used in various fields like signal processing, machine learning, and neuroscience to formulate and solve problems involving multidimensional data structures. AI generated definition based on: Tensors for Data Processing.

* Spatiotemporal data is data that contains information about both space and time. It's used in data analysis to describe how a phenomenon changes over time and space (Spatiotemporal data mining refers to the process of discovering patterns and knowledge from spatiotemporal data) 

#### Forecasting 

Each times series model has to be run through an analysis pack fto ensure that it gives reliable predictions. Some commonyl used methods are: 

* Mena square error (MSE)   
  * MSE measures the average squared difference between predicted values and actual values. It penalizes larger errors more heavily than smaller ones.  
* Root Mean squared error (RMSE)   
  *  RMSE is the square root of MSE. It provides a measure of how much prediction error is present in the same units as the data. This makes it easier to interpret compared to MSE.  
  * Interpretation: Lower RMSE values indicate better fit. It reflects how far on average the predictions are from the actual values  
* Mean Absolute error (MAE  
  * MAE measures the average magnitude of errors in a set of predictions, without considering their direction (i.e., whether the prediction is above or below the actual value).  
  * AND mean absolute percentage error.   
* R-squared (Coefficient of Determination ) \- by far most popular   
  * R-squared measures the proportion of the variance in the dependent variable that is predictable from the independent variables.

Evaluating our model

\>\>\> interpreting results (code for python can be founds in “py codes”). 

* RMSE: A lower RMSE indicates that your model’s predictions are closer to the actual values. It provides a straightforward measure of prediction accuracy.  
* MSE: Since MSE is squared, it amplifies larger errors more than smaller ones, which can be useful for understanding the impact of larger errors.  
* **MAE & MAPE**: These metrics provide additional perspectives on prediction accuracy, with MAE being less sensitive to outliers compared to RMSE, and MAPE offering an error percentage.  
  * Below 10%: Excellent model accuracy.  
  * 10% to 20%: Good model accuracy.  
  * 20% to 50%: Acceptable model accuracy, but there may be room for improvement.  
  * Above 50%: Poor model accuracy, significant room for improvement.  
* **R-squared**: Indicates how well the model explains the variability of the data. A higher R-squared value means a better fit.  
  * 0.8 to 1.0: Excellent fit, the model explains most of the variance.  
  * 0.6 to 0.8: Good fit, the model explains a substantial amount of the variance.  
  * 0.4 to 0.6: Moderate fit, some variance is explained, but the model might be missing important factors.  
  * Below 0.4: Poor fit, the model explains less than 40% of the variance, indicating that it might not be capturing the underlying patterns well.  
  *   
* ![][image8]	

### Regressions:

Multiple R

**Definition**: The correlation coefficient that measures the strength and direction of the linear relationship between the observed and predicted values of the dependent variable.

**Interpretation**:

* **Range**: 0 to 1 (or \-1 to 1 for multiple correlation).  
* **Closer to 1**: Strong positive linear relationship.  
* **Closer to 0**: Weak linear relationship.

R-Square (R²)

**Definition**: The coefficient of determination that indicates the proportion of the variance in the dependent variable that is predictable from the independent variables.

**Interpretation**:

* **Range**: 0 to 1\.  
* **Closer to 1**: A higher proportion of variance explained by the model.  
* **Closer to 0**: A lower proportion of variance explained by the model.  
* **Example**: An R² of 0.8 means 80% of the variance in the dependent variable is explained by the independent variables.

P-Value

**Definition**: The probability that the observed results occurred by chance, given that the null hypothesis is true.

**Interpretation**:

* **Low P-Value (\< 0.05)**: Strong evidence against the null hypothesis, indicating the result is statistically significant.  
* **High P-Value (\> 0.05)**: Weak evidence against the null hypothesis, indicating the result is not statistically significant.

Standard Error

**Definition**: The average distance that the observed values fall from the regression line. It measures the accuracy of the predictions made by the model.

**Interpretation**:

* **Smaller Standard Error**: More precise predictions.  
* **Larger Standard Error**: Less precise predictions.

T-Stat (T-Statistic)

**Definition**: A statistic used to determine if an individual regression coefficient is significantly different from zero, indicating a relationship between the independent variable and the dependent variable.

**Interpretation**:

* **Calculation**: T-Stat=CoefficientStandard Error\\text{T-Stat} \= \\frac{\\text{Coefficient}}{\\text{Standard Error}}T-Stat=Standard ErrorCoefficient​  
* **High Absolute Value**: Strong evidence against the null hypothesis, suggesting the coefficient is significantly different from zero.  
* **Comparison with Critical Value**: Compare the T-Stat with the critical value from the t-distribution table based on degrees of freedom to determine significance.

Putting It All Together

In the context of a regression output, here's how these metrics are used to evaluate the model:

1. **Multiple R**: Indicates the overall correlation between the observed and predicted values.  
2. **R-Square (R²)**: Shows the percentage of variation in the dependent variable explained by the model. A higher R² indicates a better fit.  
3. **P-Value**: Used to test the significance of individual coefficients. Low p-values (\< 0.05) suggest that the corresponding independent variable has a significant relationship with the dependent variable.  
4. **Standard Error**: Assesses the precision of the model's predictions. A smaller standard error indicates more accurate predictions.  
5. **T-Stat**: Tests the hypothesis that each coefficient is different from zero. A high absolute t-statistic suggests a significant relationship between the independent variable and the dependent variable.  
- ![][image9]

## **\*Greeks:** 

* Delta, 

which can help you gauge the likelihood an option will expire in-the-money (ITM), meaning its strike price is below (for calls) or above (for puts) the underlying security’s market price.

* Gamma

 which can help you estimate how much the Delta might change if the stock price changes.

* Theta 

which can help you measure how much value an option might lose each day as it approaches expiration.

* Vega 

which can help you understand how sensitive an option might be to large price swings in the underlying stock.

* Rho 

which can help you simulate the effect of interest rate changes on an option.

### **Performance evaluation:**  

* Omega ratio 

Ratio is a powerful tool for investors who want a deeper understanding of the trade-off between risk and reward, especially when considering investments that might not follow normal distribution patterns. It offers a more nuanced view by accounting for all potential outcomes, making it a valuable metric for performance evaluation.

* Jensen's Alpha

Measures the excess return of a portfolio compared to the expected return based on its beta and the market return.  
Formula: α=Rp−\[Rf+β(Rm−Rf)\]\\alpha \= R\_p \- \[R\_f \+ \\beta (R\_m \- R\_f)\]α=Rp​−\[Rf​+β(Rm​−Rf​)\]

* Treynor Ratio

Definition: Measures returns earned in excess of that which could have been earned on a risk-free investment per unit of market risk (beta).  
Formula: Treynor Ratio=Rp−Rfβ\\text{Treynor Ratio} \= \\frac{R\_p \- R\_f}{\\beta}Treynor Ratio=βRp​−Rf​​

### Asset management specific knowledge: 

* BCP \- business continueiny plan   
* Comodity exchange act, CEA, controls the commodity trading in the USA.   
* Fair \- value \- pricing  
* UTI- unique trader identifier   
* Futures exchange merchant

Futures commision merchant, entity that solictics or accepts orders to buy or sell futures contracts, options on futuresm retail off-exchange forex contracts or swaps, and accepts money or other assets from customers to support such. 

* Depository receipt. 

A depositary receipt (DR) is a negotiable certificate issued by a bank. It represents shares in a foreign company traded on a local stock exchange and gives investors the opportunity to hold shares in the equity of foreign countries. It gives them an alternative to trading on an international market.

* MTF, multilateral trading facility, 

A multilateral trading facility is a type of trading venue where financial instruments are exchanged. Brokers, market makers, banks, hedge funds and asset managers can connect to MTFs directly – becoming 'members' – while retail traders can only access the markets on offer via a provider of their choosing.

* TPA, transfer of physical asset. 

#### **Portfolio allocation** 

* Portfolio immunization: 

aims to balance the opposing effects interest rates have on price retunr and reinverstmetn return of a coupon bond. 

* cash flow matching 

Similar to portfolio immunization. To achieve this, a cash flow matching strategy makes use of cash flows from principal and coupon payments on various bonds that are chosen so that the total cash flows exactly match the liability amount

* WACC, weighted average cost of capital 

the weighted average cost of capital, representing a firm's average cost of capital from all sources, including equity and debt.

* Capital allocation line \- 

A line representing the risk-return profile of a combination of a risk-free asset and a portfolio of risky assets.

* Efficient frontier 

 set of optimal portfolios that offer the highest expected return for a defined level of risk. Is built on an assumption of MPF (modern portfolio theory). That efers to an investment theory that allows investors to assemble an asset portfolio that maximizes expected return for a given level of risk.

* Philips curve

A graphical representation showing the inverse relationship between inflation and unemployment rates.

Use Case: Used by policymakers to understand the trade-off between inflation and unemployment and to guide monetary policy decisions.

* **CAPM**, 

The Capital Asset Pricing Model, which describes the relationship between systematic risk and expected return for assets.

Use Case: Used by investors to assess the expected return of an asset based on its beta (systematic risk) and the expected market return.

* Markowitz theorem, 

A portfolio optimization theory that focuses on maximizing return for a given level of risk through diversification.

* Black-Litterman is a more advanced version of MVO. 

The model starts with a neutral, market equilibrium portfolio (e.g., the global market portfolio) and then adjusts the asset weights based on investor opinions (views) about expected returns. These views can be incorporated with varying confidence levels, making the model more flexible.

#### Allocation \- rebalancing: 

* HRP 

Hierarchical Risk Parity is a method for constructing portfolios that seeks to balance risk across various assets and asset classes, while also taking into account the hierarchical structure of assets to improve diversification and risk management.

##### 

##### Ratios

* PEG, price to earnings divided by the dividend growth rate

 Used by investors to assess the value of a stock while accounting for its growth potential.  
A PEG ratio around 1 is considered average. Values below 1 may indicate undervaluation, and values above 1 may indicate overvaluation.

* Enterprise value, 

Enterprise Value, a measure of a company's total value, including market capitalization, debt, and excluding cash. Use Case: Used by investors to evaluate a company's total value in comparison to other firms, especially in mergers and acquisitions.

* Price to free cash flow. 

Used by investors to assess the value of a company based on its ability to generate free cash flow.  
A P/FCF ratio of 15-20 is considered reasonable. Higher values may indicate overvaluation.

* PB, price per book value, 

A valuation ratio comparing a company's market price to its book value. Use Case: Used by investors to assess whether a stock is undervalued or overvalued compared to its net assets.  
The average P/B ratio is around 1.5. Values below 1 may suggest undervaluation, while values above 1.5-2 may suggest overvaluation.

* DCF, discount cashflow, 

A valuation method that estimates the value of an investment based on its expected future cash flows, discounted back to their present value. Use Case: Used by analysts to determine the present value of an investment based on its projected cash flows.

* EV/ invested capital,

A ratio comparing enterprise value to the total capital invested in the company. Use Case: Used by analysts to assess how efficiently a company is using its invested capital to generate value.  
An EV/Invested Capital ratio of 1-2 is considered average. Values significantly above or below this range may indicate efficiency or inefficiency in using invested capital.

* CAGR, compound annual growth rate. 

 The compound annual growth rate, representing the mean annual growth rate of an investment over a specified period.  
A CAGR of 5-15% is typical for established companies. Higher CAGRs may indicate high growth potential.

* Cape, 

CAPE: The cyclically adjusted price-to-earnings ratio, which averages earnings over ten years to smooth out fluctuations and provide a long-term view of valuation.  
Use Case: Used by long-term investors to assess market valuation and to identify potential periods of overvaluation or undervaluation.  
The historical average CAPE ratio is around 16-20. Higher values may indicate market overvaluation, while lower values may indicate undervaluation.

* SOTP

Sum of the Parts (SOTP) is a valuation method used to determine the value of a company by valuing each of its individual business units or segments separately and then adding them together. This method is particularly useful for conglomerates or companies with diverse business operations.

* Quick ratio \= current \- inventory) / liabilities

Aka acid-test ratio, measures the ability of a company to use its near-cash or 'quick' assets to extinguish or retire its current liabilities immediately  
**Ratio of 1 or Higher:** Indicates the company has sufficient liquid assets (excluding inventory) to cover its current liabilities. This is generally considered a good sign of financial health and short-term liquidity.  
**Ratio Below 1:** Suggests the company may not be able to meet its short-term obligations without selling inventory, which could be problematic if inventory is not easily or quickly sellable.  
**Ratio Significantly Above 1:** While a higher ratio indicates strong liquidity, an excessively high ratio might suggest that the company is not effectively utilizing its assets or may have an excessive amount of idle cash.

* Trailing twelve months (TTM) \- current share price divided by the last 3 quarterly EPS. 

figures report metrics based on the last 12 months (or four quarters) to date on a rolling basis. In addition to measuring recent trends or annual performance, TTM financial metrics are frequently used to compare the relative performance of similar companies within an industry or sector.  
The average TTM P/E ratio varies by industry but generally falls around 15-25 for many sectors. Higher values may indicate overvaluation.

* Relative PE \- comparing to benchmark. (dividing company PE by the market PE)

A relative P/E ratio of 1 indicates that the stock's P/E ratio is in line with the benchmark. Values above 1 may indicate overvaluation, and values below 1 may indicate undervaluation.

* Historic pe ratio   
* Return on capital employed

a financial ratio that can be used to assess a company's profitability and capital efficiency. In other words, this ratio can help to understand how well a company is generating profits from its capital as it is put to use.  
An ROCE of 10-15% is considered good. Higher values indicate efficient use of capital to generate profits.

* ROIC, return on capital invested 

financial performance metric that measures the profitability and efficiency of a company in generating returns from its invested capital  
ROIC above 10%: Generally considered good across many industries. A ROIC consistently above 10% suggests the company has a competitive advantage and is efficiently generating returns on its capital.

ROIC between 5% and 10%: This range can still be acceptable, particularly if the company is in a stable, mature industry or if its cost of capital is relatively low. However, it may not indicate strong value creation.

ROIC below 5%: This might be a warning sign, suggesting that the company is struggling to generate sufficient returns on its invested capital

* Cash Return on Invested Capital (CROIC), 

also known as Cash Return on Capital Invested (CROCI), is a valuation ratio that measures a company's cash flow-based return on investments \- Anything above 10% is considered good. 

* Debt coverage ratio  (DCR)

The Debt Coverage Ratio (DCR), also known as the Debt Service Coverage Ratio (DSCR), is a financial metric used to assess an entity's ability to service its debt. It measures the cash flow available to cover debt obligations, including interest and principal payments. This ratio is particularly important for lenders and investors to evaluate the risk associated with lending to or investing in a company or property.

* A normalized price-to-earnings (P/E)

ratio, also known as the Shiller Ratio or Cyclically Adjusted PE Ratio (CAPE ratio), is a version of the P/E ratio that compares a company's price to its average inflation-adjusted earnings over the previous 10 years.

* Equity to enterprise value bridge (This bridge helps in understanding how the value of a company’s equity translates into its overall enterprise value by accounting for its capital structure and financial position.)

Involves stripping market cap (or equity value) of things as cash on hand, debt, and other (ie interest payments). 

* Sharpe (risk adjusted return metric)c

Sharpe ratio is risk efficiency; it assesses the return of an investment compared to its risk.  
Rx – Rf) / StdDev Rx :::: (expected return \- rf) / (stdv \* expected return)

* Sortino ratio 

The Sortino ratio is a measurement of an investment's risk-adjusted return that's based on historical data. It's a variation of the Sharpe ratio.   
(useful for looking more in depth for the reason of the risk). 

* Kelly Ratio 

Basically, the Kelly percentage provides information on how much one should diversify (excellent reference when speaking to investors).   
	The Kelly Ratio, also known as the Kelly Criterion, is a formula used to determine the optimal size of a series of bets or investments in order to maximize long-term capital growth while minimizing the risk of ruin. It is widely used in gambling and investing to calculate the ideal proportion of capital to wager based on the probabilities of winning and losing.

###### *Valuation:* 

* Sensitivity analysis 

is a financial modeling technique used to assess how the variation in different input variables (such as **sales growth, cost of goods sold, or discount rates**) impacts an outcome or key metric (like net income or the valuation of a company). It helps identify which variables have the most influence on the result, allowing for better understanding and management of potential risks.

* DDM vs dcf \- differences 

**Cash Flow Basis**: DDM focuses only on dividends, which are a part of the cash flow to equity, while DCF considers total free cash flow available to both debt and equity investors.  
**Application**: DDM is best for companies with a stable and predictable dividend policy, whereas DCF is more versatile and can be applied to companies at various stages of growth, whether they pay dividends or not.  
**Output**: DDM directly values equity by estimating what shareholders can expect to receive in dividends. In contrast, DCF can value either the whole firm (enterprise value) or just the equity portion, depending on the cash flows used.

* IRR \- internal rate of return 

![][image10]  
The **Internal Rate of Return (IRR)** is the percentage rate at which the present value of a series of future cash flows (both incoming and outgoing) equals zero. It represents the rate of return at which an investment breaks even. (growth per year) 

* WACC, weighted average cost of capital (calcualted in DCF as a rate of discount, rate by which you devalue future cash flows). 

The Weighted Average Cost of Capital (WACC) formula calculates a company's average cost of capital from all sources, weighted by their respective proportions in the company's capital structure.

#### Portfolio Attribution:  Attribution analysis

* Attribution analysis helps to understand the sources of a portfolio's returns relative to a benchmark. It breaks down performance into different components, typically focusing on asset allocation, security selection, and interaction effects.  
  *   
* **Key Components:**  
  * Asset Allocation: Measures the impact of the decision to allocate investments across different asset classes, sectors, or regions.  
  * Security Selection: Analyses the contribution to performance from selecting individual securities within a given asset class or sector.  
    * Within a specific class   
  * Interaction Effects: The combined effect of asset allocation and security selection.  
* **Methods:**  
  * **Brinson-Fachler Model:** A popular model that decomposes returns into allocation and selection effects. (total excess return).   
    * **Total Excess Return** (Active Return) \= Allocation Effect \+ Selection Effect \+ Interaction Effec  
      * Allocation effect= (Actual Weight \- Benchmark Weight) × (Benchmark Return \- Total Benchmark Return)  
        * Simple Explanation: The allocation effect tells you how much of your portfolio's performance is due to how you distributed (or allocated) your money across different segments (like sectors, regions, or asset classes) compared to a benchmark. It's about the "where" you invested.  
      * Selection effect= Benchmark Weight × (Actual Return \- Benchmark Return)  
        * Simple Explanation: The selection effect shows how well your specific choices within each segment performed compared to the benchmark. It's about the "what" you invested in within those segments.  
      * Interaction return=  (Actual Weight \- Benchmark Weight) × (Actual Return \- Benchmark Return)  
        * : The interaction effect is the combined impact of your allocation and selection choices. It looks at how your decision to both over- or underweight a segment and the performance of your specific choices within that segment work together.  
        * In other words if your interaction return is positive you earned from correct allocation and selection (or lost0   
  * **Factor-Based Attribution:** Uses factors (e.g., value, growth, momentum) to attribute performance.  
    * Unlike traditional attribution methods that focus on allocation and selection effects, factor-based attribution looks at how different factors, such as market risk, size, value, momentum, and others, contribute to the portfolio's performance.  
      * Factor based attribution \= Sum of (Factor Exposure \* Factor Return) \+ Residual Return  
        * Market factor :   
          	Market Exposure \* Market Return  
        * Value contribution   
          * Value Exposure \* Value Return  
        * Size conturbation   
          * Size Exposure \* Size Return  
      * This method looks at these individually.   
* **Tools:**  
  * **Software Platforms:** Tools like Bloomberg PORT, FactSet, or MSCI Barra are often used for attribution analysis.  
  * **Data Inputs:** Requires detailed portfolio data (e.g., holdings, weights, returns) and benchmark data.

2\. Performance Analytics

Performance analytics involves measuring and evaluating how well a portfolio is performing relative to its objectives or benchmarks. This includes assessing returns, risk, and efficiency.

* **Key Metrics:**  
  * **Total Return:** The overall return of a portfolio over a specified period.  
  * **Risk-Adjusted Return:** Metrics like Sharpe Ratio, Sortino Ratio, and Treynor Ratio assess return relative to risk.  
  * **Alpha:** The excess return of the portfolio over the benchmark, adjusted for risk.  
    * α=Rp​−(Rf​+β×(Rm​−Rf​))  
  * **Beta:** Measures the portfolio's sensitivity to market movements.  
    * β=Var(Rm​) **/** Cov(Rp​,Rm​)​  
  * **Tracking Error:** The standard deviation of the difference between the portfolio and benchmark returns, indicating consistency with the benchmark.  
    * ![][image11]  
      * Low Tracking Error: Indicates the portfolio closely follows the benchmark, meaning the portfolio is likely to have returns similar to the benchmark.  
      * High Tracking Error: Indicates the portfolio deviates significantly from the benchmark, meaning the portfolio's returns are less predictable relative to the benchmark.  
      * This measure helps investors understand how much risk the portfolio adds relative to the benchmark and is crucial for evaluating active management strategies.  
* **Performance Reporting:**  
  * **Time-Weighted Return (TWR):** Eliminates the effect of cash flows to provide a true measure of portfolio manager performance.  
    * The Time-Weighted Return measures the performance of an investment portfolio without being affected by cash flows (deposits or withdrawals  
      * ![][image12]  
  * **Money-Weighted Return (MWR \- IRR):** Takes into account the size and timing of cash flows, often used for evaluating investor performance.  
    * The Money-Weighted Return accounts for the size and timing of cash flows into and out of the investment. It reflects the actual performance experienced by the investor, considering when and how much money was invested  
    * ![][image13]  
    * Only negative when you are loosing money  
  * **Benchmark Comparison:** Regularly comparing performance against a relevant benchmark to evaluate relative success.  
  * Absolute return    
    *  Return measures the return of an investment without reference to any benchmark or index. It focuses solely on the actual return achieved over a period.

## 

## **\*Programming** 

* Kdb \+Q is the programming language for high frequency training seamless live data  
* PyTorch is a fully featured framework for building deep learning models, which is a type of machine learning that's commonly used in applications like image recognition and language processing. Written in Python, it's relatively easy for most machine learning developers to learn and use.  
* Loose coupling, in the context of software design, refers to a design approach where components within a system have minimal dependencies on each other. This means that changes to one component have little or no impact on other components, leading to increased flexibility, scalability, and maintainability. Essentially, loosely coupled systems allow for components to operate more independently and communicate through standardized interfaces or protocols.   
* Modularity, in general, refers to the degree to which a system's components may be separated and recombined, often with the benefit of flexibility and variety in use. It involves breaking down a complex system into smaller, independent, and interchangeable modules. This principle is applied across various fields like software development, design, and even biology, with each domain having its own nuances.   
* DBT tool 0 data build tool \- is an open source frmaiwrk for transforming raw data into meaningful insights whiting a data warehouse using sql, enabling version-controlled scalable and auditable data transformation workflows.   
  * Perfect cv for big 5 amazon meta et  
* iterative substructuring

Iterative substructuring is a method used to solve large mathematical problems by breaking them down into smaller, more manageable pieces. Here's a simple explanation:Break it Down:Solve Smaller Pieces: Combine Solutions:

* rust language

ust is a multi-paradigm, general-purpose programming language that emphasizes performance, type safety, and concurrency. It enforces memory safety—meaning that all references point to valid memory—without a garbage collector.

* compiler

A compiler is a computer program that translates source code written in a high-level programming language into a low-level programming language or machine code that a computer can understand and execute. The result of this process is usually an executable file that can be run on a target machine or platform

* Natural language processing \- computer understanding human language and communicating without the output of code (solved in 1920s).   
* IDLE python \- IDLE is where you test stuff. Python is a language. Your python code is typed in a plain note and once saved you can run it on IDLE to see if your code works.  
* Exponential Smoothing

Exponential smoothing is a time series forecasting technique used to smooth out data points and make short-term forecasts. It's particularly effective for datasets with a high level of noise or randomness. The key idea is to apply weights that decrease exponentially over time, giving more importance to recent observations while not completely discarding older data.

- Simple Exponential Smoothing (SES):  
- Holt’s Linear Trend Model:  
- Holt-Winters Seasonal Model:  
* **FP32** (Floating Point 32-bit): FP32 refers to a data format where numbers are represented in 32 bits (4 bytes):

It's the standard floating-point format used in many computations, including deep learning.  
FP32 provides high precision, allowing for accurate representation of decimal numbers but requires more memory and computational resources compared to lower precision formats.  
It's commonly used for training deep neural networks where precision is crucial for convergence and accuracy.

* **FP16** (Floating Point 16-bit): FP16 refers to a data format where numbers are represented in 16 bits (2 bytes).  
* Epoch

An epoch is when all the training data is used at once and is defined as the total number of iterations of all the training data in one cycle for training the machine learning model. Another way to define an epoch is the number of passes a training dataset takes around an algorithm.

* Dynamic programming 

Dynamic programming is a computer programming technique where an algorithmic problem is first broken down into sub-problems, the results are saved, and then the sub-problems are optimized to find the overall solution — which usually has to do with finding the maximum and minimum range of the algorithmic query.

* Loop in time \- in python specifically a reference to a block of code you want to be run a specific number (numeorus) of iterations.   
* Call API, collect a protocol of api (usually on the whole data set, so if 250 calls limit).   
* **Statsmodels** \- library \- [link](https://www.statsmodels.org/stable/index.html) 

statsmodels is a Python module that provides classes and functions for the estimation of many different statistical models, as well as for conducting statistical tests, and statistical data exploration. An extensive list of result statistics are available for each estimator. The results are tested against existing statistical packages to ensure that they are correct. The package is released under the open source Modified BSD (3-clause) license. The online documentation is hosted at statsmodels.org  
![][image14]

* Metadata 

ss data that provides information about other data, such as its purpose, creation date, or author. It can help make it easier to track and work with specific data. Metadata can be used for many types of unstructured data, including images, videos, spreadsheets, and web pages.

* The Tkinter Button widget is a graphical control element used in Python's Tkinter library to create clickable buttons in a graphical user interface (GUI)  
* OCAML

OCaml is known for its strong type system, which helps catch errors at compile time. It also has garbage collection, which allows developers to focus on application logic instead of memory management. Commonly used for its financial derivatives risk management application capabilities. 

* The Augmented Dickey-Fuller 

The ADF test is a powerful tool for testing the stationarity of time series data, which is essential for accurate modeling and forecasting. By performing the ADF test, you can determine if your time series data needs to be differenced or transformed to achieve stationarity before applying further time series analysis techniques. \>\>\> test if its seasonal, ie if its stationary it just goes up continuously. 

* Json modelling in python (basically under 10 mili seconds to execute a trade. 

JSON (JavaScript Object Notation) is a lightweight data-interchange format that is easy for humans to read and write and easy for machines to parse and generate.

* Parameter estimation is the process of computing a model's parameter values from measured data. You can apply parameter estimation to different types of mathematical models, including statistical models, parametric dynamic models, and data-based Simulink® models.  
* An MCP (Model Context Protocol) server acts as a bridge, facilitating communication between AI models and external tools, services, and data. It allows AI agents to interact with a wider range of resources by providing a standardized way for them to access and utilize external data and capabilities. Essentially, it's a way for AI models to "talk" to other systems in a consistent and predictable way.

### Machine learning: 

* Jump diffusion   
  * Continuous Diffusion: Normal price changes (e.g., Brownian motion).  
  * Jumps: Sudden, large price changes (random Poisson process).  
* Stochastic optimization 

A method for optimizing under uncertainty by incorporating randomness in the optimization process.  
Use Case: Applied in financial modeling and portfolio management to account for uncertainty in market returns and to optimize investment strategies.

* A command-line interface (CLI) is a means of interacting with a computer program by inputting lines of text called command-lines  
* In quantitative trading (QT), ML algorithms analyze large amounts of financial data to identify patterns, trends, and anomalies that might not be obvious to human traders. This allows traders to build models that learn from historical market data, identify hidden correlations, and make predictions about future stock price movements  
* **Q-Learning**: A popular RL algorithm where the agent learns a value function that indicates the expected utility (reward) of taking a particular action in a given state.  
* Model Predictive Control (MPC)

MPC involves predicting future outcomes based on a model and optimizing the control actions to achieve the best results over a future horizon. It’s particularly useful in trading for adjusting positions based on forecasts of price movements.

* Bayesian Optimization

Bayesian optimization is a probabilistic model-based approach to finding the minimum or maximum of a function that is expensive to evaluate. In trading, it can be used for optimizing parameters of trading algorithms, such as risk thresholds or strategy settings.

* Reinforcement learning (RL) is a type of machine learning where an agent learns to make decisions by receiving rewards or penalties. In trading, RL can be used to develop strategies that learn and adapt over time to maximize cumulative rewards (such as profits).  
* Bellman equation 

The Bellman Equation is a recursive decomposition used to solve optimization problems. It breaks down a dynamic optimization problem into simpler subproblems, solving them sequentially

* Hamilton-Jacobi-Bellman equation

The Hamilton-Jacobi-Bellman Equation is the continuous-time counterpart of the Bellman Equation. It arises in the context of optimal control problems for continuous-time dynamic systems. The HJB Equation is a partial differential equation that provides the necessary condition for optimality.

* **Binary classification** 

is a type of classification task in machine learning and statistics where the goal is to categorize instances into one of two distinct classes or categories. In a binary classification problem, each instance or data point is assigned to one of two possible outcomes Two Classes: The outcome variable has only two possible values, often labeled as positive and negative, or 1 and 0\.

* F statistic:

The F-score is a metric used in machine learning, data science, and statistics to evaluate model performance by combining precision and recall into a single score. It's especially useful for binary classification tasks and imbalanced datasets. The F-score is also relevant in information retrieval contexts, such as search engines and recommendation systems.

* Brownina movement

Type of stochastic noise, whihv you can find in physics where the molecules move randomly under the impact of surrouniding atmosphere. 

* **Exponential Smoothing Filter**: Weighs recent data more heavily to react quickly to changes.  
* **Kalman Filter**: Estimates system states from noisy measurements using mathematical techniques.  
* **Butterworth Filter**: Removes high-frequency noise, preserving low-frequency signals.  
* **Gaussian Filter**: Smooths data by averaging points within a specific range, based on a Gaussian function.  
* **Wavelet Filter**: Decomposes signals into frequency bands to remove specific frequencies.  
* **Savitzky-Golay Filter**: Smooths data using polynomial fitting while preserving signal features.  
* **Fourier Transform Filter**: Converts data to the frequency domain to filter specific frequencies.

## \*Data/ soft: 

* Data lineage tracks where data originates, how it moves through systems, and how it is transformed. It is important for governance, debugging issues, regulatory compliance, and ensuring users trust the data.

Imagine you have a Spark cluster made up of multiple computers. Each of these computers is a **node** in the cluster.

* A node is essentially a single machine or computer that is part of a larger distributed system (like a cluster).  
* Each node has its own CPU, RAM, storage (hard drive), and network interface.  
* In distributed computing, multiple nodes work together, sharing the workload to process data more quickly. Each node runs parts of the computation.  
* Databricks is a cloud-based data and AI platform that helps businesses analyze, manipulate, and study large amounts of data:  
* ETL (extract-transform-load)

is a set of processes that moves data from various sources to a target system by extracting, transforming, and loading it

* “Collaterla management tool” \- **Calypso (Adenza)**  
  *  Comprehensive platform for trading, risk, and collateral management.  
  * – Offers real-time margining and collateral optimization  
* ELT 

ELT (Extract, Load, Transform) is a modern alternative to the traditional ETL (Extract, Transform, Load) process. Unlike ETL, which transforms data before loading it into the destination, ELT loads raw data directly into a destination (typically a cloud-based data warehouse) and then performs transformations there. This shift simplifies the data replication process by removing the need for intermediate transformation engines, utilizing the destination’s processing power for transformations instead.

* Infrastructure: ETL relies on external processing engines for pre-load transformations, while ELT uses the processing capabilities of the destination system.  
* Use Cases: ETL is better for systems that require pre-formatted data due to constraints like data type incompatibilities or security limitations. ELT is optimal for scalable, cloud-native data warehouses (e.g., Amazon Redshift, Google BigQuery) where raw data can be transformed as needed, making it more flexible for evolving data needs.

ELT stands for "extract, load, and transform" — the processes a data pipeline uses to replicate data from a source system into a target system such as a cloud data warehouse.

* Apache Spark is an open-source, distributed computing system designed to process large amounts of data quickly and efficiently. Here's a simplified explanation:  
  * **Distributed Processing**: Spark breaks down big data into smaller chunks and processes them across multiple computers (nodes) in a cluster. This parallelism allows it to work faster than a single machine.  
  * **In-Memory Computing**: One of Spark's key features is its ability to store data in memory (RAM), which makes processing much faster than traditional systems that rely on reading and writing data to disk.  
  * **Unified Platform**: Spark can handle different types of tasks—like batch processing (large-scale data processing jobs), real-time streaming (processing data as it comes in), and machine learning—within one framework.  
  * **Ease of Use**: You can write Spark programs in several programming languages, including Python, Scala, Java, and SQL, making it flexible for different users.  
  * **Fault-Tolerance**: If any part of the processing fails, Spark can recover the data and restart the computation, thanks to its robust system of "resilient distributed datasets" (RDDs), which track the transformations applied to data.  
    * Example: Imagine you have a huge amount of customer transaction data from an online store. Spark can take that data, divide it across many computers, and quickly calculate things like total sales, customer behavior patterns, or popular products. It can do this very efficiently by processing in parallel and using memory for faster results.  
    * In short, **Apache Spark** is a fast, scalable tool for big data processing, providing real-time and batch processing, and it supports a range of applications, from analytics to machine learning.  
* Rust programming language \- excellent for low latency environments with minimal delay. (as well as for building out execution engines). E.g. execution of trader order, algorithmic eexectuiion, HFT, Smart order routing (SOR  
* ITIL, or Information Technology Infrastructure Library, is a well-known set of IT best practices designed to assist businesses in aligning their IT services with customer and business needs

* **JSON \- JSON RESTful API automation.**

2\. Web Scraping  
Web scraping involves programmatically extracting data from websites. This can be useful for gathering information not readily available via APIs.

Common Libraries for Web Scraping in Python:  
Beautiful Soup: For parsing HTML and XML documents.  
Requests: For making HTTP requests to retrieve web pages.  
Scrapy: A powerful framework specifically designed for web scraping.  
1\. Web Services  
Web services allow different applications to communicate with each other over the internet. They typically use HTTP as a protocol and often send and receive data in JSON format. This makes it easier for different systems to interac

Root Cause Analysis (RCA) is a method used to identify the underlying reasons for a problem or incident. In the context of asset management, conducting an RCA can help firms understand why certain events occurred, enabling them to mitigate risks and improve processes. 

Straight Through Processing (STP) refers to the automated process of completing financial transactions with minimal human intervention. It aims to streamline the trading, clearing, and settlement processes, reducing manual handling, errors, and processing times

CI/CD (Continuous Integration and Continuous Deployment/Delivery) tools are used to automate the processes of building, testing, and deploying applications. They help streamline the software development lifecycle, ensuring that code changes are tested and delivered quickly and reliably

* **Snowflake:** 

Snowflake is indeed a cloud-based data platform, but it offers much more than just a simple database. It provides a comprehensive solution for data warehousing, analytics, and data sharing, which can be particularly beneficial in the asset management industry. Here’s how Snowflake is used in asset management:

Key Features of Snowflake  
Cloud-Native Architecture: Snowflake operates on cloud infrastructure (AWS, Azure, Google Cloud) and leverages the scalability, flexibility, and performance of the cloud.

Data Warehousing: It serves as a centralized repository where asset managers can store and analyze large volumes of structured and semi-structured data.

Separation of Storage and Compute: Snowflake allows users to scale storage and compute resources independently, enabling cost-effective and flexible data processing.

Concurrency and Performance: It supports multiple users and workloads simultaneously without performance degradation, making it suitable for collaborative environments.

Data Sharing and Collaboration: Snowflake's secure data sharing capabilities enable asset managers to share data with clients, partners, and regulators seamlessly.

Support for Semi-Structured Data: Snowflake can handle various data formats, including JSON, Avro, and Parquet, allowing asset managers to work with diverse data sources.

* Soft releases: 

Scheduling tool. Batch processing \- would be essential knowledge for a system analyst 

* In terms of the process as a whole: **Software Development Lifecycle (SDLC)**.  
* Planning \-\> Design \-\> Development \-\> QA \-\> Pre-Release Testing \-\> UAT \-\> Deployment (into production) \-\> Support & Maintenance \-\> (iterations of) Review & Feedback \-\> Iteration (repeats if it is rolling bases)  
* Quality assurance (QA) vs User Acceptance Testing (UAT) 

![][image15]

* Azure   
  * Microsoft Azure is a cloud computing platform that provides a variety of services, including computing power, analytics, storage, and networking. It supports a wide range of programming languages and frameworks and is often used for building, deploying, and managing applications through Microsoft-managed data centers.  
  *   
  * Subtechniques  
  * In the context of cybersecurity, subtechniques are more specific methods or tactics within a broader technique framework. For instance, in the MITRE ATT\&CK framework, subtechniques provide a more granular view of how adversaries can achieve specific objectives. Azure's security features can help organizations implement measures to detect and respond to such techniques.  
  *   
  * Patching Those Things Together  
  * This phrase can refer to the integration of various tools, services, and techniques within a technology stack. In Azure, this might involve using different services (like Azure Functions, Azure Logic Apps, or Azure DevOps) to create a seamless workflow or solution. For example, you could connect Azure’s machine learning capabilities with data storage solutions and analytics services to create a comprehensive data pipeline.  
  *   
  * No-Code Environment  
  * A no-code environment allows users to build applications or workflows without extensive programming knowledge. Azure offers services like Power Apps and Azure Logic Apps, which enable users to create apps and automate workflows using a graphical interface. This approach empowers business users and accelerates the development process by allowing them to focus on functionality rather than code.  
  *   
  * Bringing It All Together  
  * You can leverage Azure’s services in a no-code environment to build solutions that integrate various subtechniques for cybersecurity or other purposes. For example, you might use Azure Logic Apps to automate responses to security alerts while utilizing Azure’s built-in security tools to monitor for subtechniques. This approach can lead to more effective management and deployment of applications while enhancing security measures.  
      
* AWS   
  * Data Storage and Management: Services like Amazon S3 and Amazon RDS help asset managers securely store and manage large volumes of financial data.  
  * Computing Power: Amazon EC2 offers scalable computing resources for running complex financial models and analyses.  
  * Analytics and Machine Learning: AWS provides tools such as Amazon SageMaker and Amazon QuickSight for data analytics and predictive modeling, enabling better investment decisions.  
  * Security and Compliance: AWS offers robust security features and compliance certifications, ensuring that sensitive financial data is protected.  
  * Collaboration and Workflow Automation: Services like AWS Lambda and Amazon AppFlow can automate processes and integrate with other applications to enhance operational efficiency.  
* Snowflake \- centralised repository for data sharing   
* Alteryx \- basically a tool for ETL (export, transform, load) for various sources of the organisaiton 

#### Data managing and projects: 

- Agile methodology 

An iterative approach to project management and software development that focuses on collaboration, flexibility, and customer feedback for continuous improvement.

- Jira   
  - The most common tool, helps track plan and organise the work.   
  - Kanban   
    - A visual Agile methodology that focuses on managing work as it flows through different stages, using a board with columns (e.g., To Do, In Progress, Done) to optimize efficiency and limit work in progress (WIP).  
  - Scrum  
    - A framework within Agile that uses time-boxed iterations called sprints, emphasizing roles (like Scrum Master and Product Owner), daily stand-ups, and a structured workflow to deliver incremental progress.  
-   
- Data lakehouse 

A data lakehouse is a new, open data management architecture that combines the flexibility, cost-efficiency, and scale of data lakes with the data management and ACID transactions of data warehouses, enabling business intelligence (BI) and machine learning (ML) on all data.

###### *Data claude management & unstructured data* 

![][image16]

![][image17]

## **Hardware**: 

* Ram \- memory, or how fast it is being processed on the capacity of memory. Key to running data heavy applications or colliding them (even for cloud solutions too).   
  * Goes toe to toe with the GPU.  
* **Control Unit** (CU): manages the execution of instructions, fetching them from memory, decoding them, and controlling the flow of data within the CPU (central processing unit).  
* **Cache Memory:** a small but extremely fast type of memory located within the CPU that stores frequently accessed data and instructions to reduce the time needed to access them from the slower main memory (RAM). CPUs typically have multiple levels of cache, including L1, L2, and L3 caches. L1 cache is the smallest but fastest, while L3 cache is larger but slower. A well-balanced cache hierarchy ensures that the CPU can efficiently access data at different levels of granularity.  
* **Clock Speed**: generates a series of electronic pulses that synchronize the operations of the CPU's components. The clock speed, measured in Hertz (Hz) or gigahertz (GHz), determines how many instructions the CPU can execute per second.  
* **GPU** (Graphics Processing Unit) is a specialized electronic circuit component that accelerates computationally intensive tasks. Unlike CPUs, GPUs excel at parallel processing, enabling faster training of models, processing of large datasets, and running complex algorithms. GPUs are primarily used in computers to handle tasks that would otherwise burden the central processing unit (CPU). By offloading these tasks to a dedicated GPU, computers can achieve better performance and efficiency, particularly in DL (Deep Learning) tasks.  
* **Parallel Processing:** CPU cores enable parallel processing by allowing multiple tasks or instructions to be executed simultaneously. This can lead to improved performance and efficiency, especially in multitasking scenarios or conducting ML model training.  
* **Multi-core CPU**s: Modern CPUs often have multiple cores integrated onto a single chip, known as multicore processors, allowing for even greater parallelism and performance scaling e.g. a dual-core CPU has 2 cores, a quad-core CPU has 4 cores, and so on.   
* **Threads**: Each core can typically handle multiple threads of execution, allowing for further parallelism within a single core. Hyper-Threading (patented by Intel) or Simultaneous Multithreading (SMT) (AMD equivalent) technologies enable each core to execute multiple threads simultaneously, effectively doubling the number of virtual cores.  
* **CPU cores vs GPU cores:** CPU cores are optimised for general-purpose computing tasks, offering high-speed processing for sequential tasks with low latency. In contrast, GPU cores are specialised for parallel processing, featuring many smaller cores capable of executing numerous tasks simultaneously. While CPUs offer flexibility and versatility, GPUs excel at highly parallelisable tasks such as rendering graphics and executing machine learning algorithms.  
* RAM (Random Access Memory) is a type of volatile “non-permanent” computer memory (data lost when computer is powered off) that stores data and instructions temporarily while a computer is running. RAM is used by the CPU to access and manipulate data quickly. The capacity of RAM determines how much data and program instructions can be stored simultaneously, and it’s typically measured in gigabytes (GB).  
* **HDD** (Hard Disk Drive) stores data permanently (data kept when computer is powered off) on spinning magnetic disks (platters) coated with a magnetic material. They use read and write heads to access and modify data on the magnetic disks, which rotate at high speeds.  
* **SSD** (Solid State Drive) is an alternative permanent data storage to HDD that uses a solid-state flash memory to store data electronically. SSD memory is also referred as NAND flash memory, which is composed of memory cells arranged in a grid or matrix, with each cell storing multiple bits of data using electrically isolated floating-gate transistors.   
* **VRAM** (Video Random Access Memory) refers to the dedicated memory on the GPU that stores and manages graphical data. While VRAM is primarily associated with gaming and graphical applications, it can also impact certain data science tasks, especially those involving visualisation, image processing, and DL. GPUs with large VRAM will be able to handle datasets far more efficiently during a DL training workflow.  
* Machine learning GPU,   
  * hile adept at managing routine tasks like browsing and office software, as well as lightweight data science operations, integrated GPUs lack the capability to tackle demanding workloads such as DL (Deep Learning). Examples of prevalent integrated GPUs include Intel® Iris Xe graphics and AMD Radeon™ graphics. Integrated GPUs are usually located into the motherboard itself.  
  * **Discrete GPU** : NVIDIA RTX series, or AMD Radeon RX series.  
    * Some examples of discrete GPUs which are separate from CPU and have their own VRAM (which increases the capacity of a laptop processing speed).   
    * Discrete GPUs general offer higher performance especially for things like data science, automation, machine learning.   
* GPU advantages & disadbentages:   
  * The primary rationale for leveraging a GPU lies in its advantages for DL (Deep Learning) computations:  
  *   
  * A typical CPU is designed to balance several varying workloads, while a GPU is optimised to do very many simple computations in parallel.  
  * Offloading tasks from the CPU allows for more concurrent jobs on the same instance, thus alleviating network load.  
  * The rule of thumb is that GPUs deliver DL output approximately 3x-12x faster than CPUs of equivalent cost for DL tasks depending on the dataset and ANN architecture.  
  * By harnessing the parallel processing prowess of GPUs, training duration can be slashed from weeks to days, and even further from days to hours.

  That said, GPUs have also several disadvantages worth mentioned:

  *   
  * GPUs are not optimal for serialised CPU tasks such as I/O (input/output) operations, preprocessing, post-processing, and evaluating metrics.  
  * GPU memory limitations may arise with larger datasets, necessitating multi-GPU configurations, hybrid CPU-GPU setups or more expensive GPUs with higher VRAM.  
  * GPUs are more expensive than CPUs, especially high-end models required for intensive computations.  
  * GPUs typically consume more power compared to CPUs, leading to higher energy costs and potentially requiring more robust cooling solutions. 

##### Networking and time synchronization technologies that are often sought after in IT, network engineering, or trading environments: 

* **NTP (Network Time Protocol)** is most relevant in wealth management firms like Rathbones. It ensures that the company's internal systems, transaction logs, audit trails, and client reporting systems have synchronized timestamps.  
* TCP/IP:

Knowledge of the Transmission Control Protocol/Internet Protocol suite, which forms the foundation for communication over the internet and in most networks. Understanding how data is transmitted, routed, and managed across networks is essential for diagnosing and optimizing network performance.

* Multicast:

Familiarity with multicast networking, a technique for efficient data distribution where information is sent to multiple recipients simultaneously. This is common in real-time data distribution, such as market data feeds in financial trading systems.

* tcpdump:

Experience with tcpdump, a powerful command-line network packet analyzer used to capture and analyze network traffic. It's essential for troubleshooting, debugging network issues, and understanding data flow in TCP/IP networks.

* Clocking (PTP, NTP):

Knowledge of clock synchronization protocols, such as PTP (Precision Time Protocol) and NTP (Network Time Protocol), which ensure that systems are accurately synchronized to the same time. PTP provides highly precise time synchronization, often used in industries like finance, while NTP is a more general-purpose protocol for keeping network clocks in sync.

* 

### Continued:

\>\>\>lecture number 2 \-[link](https://www.cfauk.org/pi-listing/from-zero-to-hero---a-data-scientists-guide-to-hardware-part-2),

- Further writing on how to integrate the different chips and the current offering of the market.

Cloud service providers like AWS, GCP, and Azure offer remote GPU instances on a pay-as-you-go basis.

* A100: The 'A' stands for Ampere, which is the architecture of the GPU. It is a high-performance GPU accelerator designed for data centres and is widely used in cloud computing environments for tasks such as training deep learning models, running inference, and performing high-performance computing (HPC) workloads.  
* H100: The 'H' stands for Hopper, which is the architecture succeeding Ampere with higher performance, particularly to deal with more demanding deep learning workloads and basic generative AI projects. 

![][image18]

## **\* All other industry/business terms** 

* OMS: 

Order tracking and management.

* EMS: 

Trading execution tools (marketaxess, tradeweb, bloomberg). 

* Execution Engine: 

Handles the technical execution of trades. (Smart Order Routers, FIX protocol)

* Volatility Smile 

 common graph shape that results from plotting the strike price and implied volatility of a group of options with the same underlying asset and expiration date.  
![][image19]

* Crims

Charles river investment management system

* Churn analysis 

Churn analysis, also known as customer churn analytics or customer attrition analytics, is a process that businesses use to understand why customers leave their product or service. The goal is to identify the factors that lead to customer attrition so that businesses can take action to retain customers and improve loyalty.

* Ergo \- therefore   
* In situ \- in the original place  
* In vitro \- taking place outside the living organism   
* Aphorism \- general truth   
* Pro rata \- proportional   
* Status quo \- existing state of affairs.   
* Modularity 

the quality of consisting of separate parts that, when combined, form a complete whole: A system lacks modularity when a tweak to one of its components affects the functioning of others.

* A trade repository (TR) is a database that stores transaction data for derivatives and securities financing transactions (SFT). TRs were established after the global financial crisis to improve transparency in the derivatives market and help authorities identify risks in the markets.  
* Condratief theorem 

Kondratiev theory, also known as Kondratiev waves or K-waves, is an economic theory developed by the Russian economist Nikolai Kondratiev in the early 20th century. It posits that capitalist economies experience long-term cycles of boom and bust, typically lasting between 40 to 60 years. 

* Novation: 

Novation refers to the process of substituting the original contract with a replacement contract, where the original party agrees to forgo any rights afforded to them by the original contract. In most novation agreements, the parties agree to extinguish the original contract and replace it with an entirely new contract.

* Custodian 

a person who has responsibility for taking care of or protecting something. Can then fund trades to facilitate their execution (large banks are by far the largest custodian service providers). 

* EUDA, end user developed applications   
* Reconcile \- check   
* Consolidate \- the action or process of making something stronger and more solid.   
* Revolving trading facility. 

A revolving loan or line facility allows a business to borrow money as needed for funding working capital needs and continuing operations.

* BRD, business requirement document   
* Dilution levy, 

an allocation of a fund's trading costs to the investments which have created those costs

* CTM, central clearing matching platform 

The CTM solution provides seamless connectivity from trade execution to settlement, including direct connectivity via FIX from front office to middle office trade processing as well as via the SWIFT network to a full community of custodian banks for the purposes of settlement notification. And, when used in conjunction with ALERT, you can automatically enrich trades with account and standing settlement instructions (SSI), ensuring all account information is accurate.

* Custodian VS countrerparty order matching: 

in most cases, if you’ve agreed on a price and left it to the custodian to handle the trade, and the counterparty is aware of the agreement, the order can still be matched without further communication from you.   
\>\>\> counterparty matching, confirming the details of a trade before finalising transaction. (custodian receives and facilitates asset transition from the counterpatty to you). 

* Additional Tier 1 (AT1) capital

is composed of instruments that are not common equity. In the event of a crisis, equity is taken first from Tier 1\. Many stress tests use Tier 1 capital as a starting measure to gauge a bank's liquidity and ability to survive a challenging monetary event.

* LTD vs LLP  
  * Partners are taxed in bands of 20%, 40%, and 45%, and dividends are taxed in bands of 7.5%, 32.5%, and 38.1%.   
  * LLP allows for the amount of income to be distributed however it should be every year   
  * Setting up LLP is £70 in the uk   
  * LTD has a protection of personal asset (limited libalitiy), opposed to LLP where there may be liability (although this is defined)  
  * Generally LTDs are easier to file and manage as they do not experience as much of periodic changes.   
  * LTD has articles of association of the company \- which defines how income is distributed.   
  * LTD pays corporation tax.   
  * LLP doesnt pay tax itself, the tax instead is paid by each member.   
* A security master,

 is a data set of financial security reference information that's used by financial market participants to organise and make data available for trading, risk, finance, and clearing and settlements

## **Accounting:** 

* Capex 

The capex to cash flow ratio is a method to measure the efficiency at which a company utilizes its operating cash flow (OCF) towards the purchase of fixed assets (PP\&E). The calculation of the capex to cash flow ratio involves comparing a company's capital expenditures to its operating cash flow (OCF).  
financial metrics that measure how a company uses its cash flow to invest in fixed assets, such as property, plant, and equipment

* Headcount   
* Net working capital   
* Interest and debt

![][image20]

##### 

##### **Quant knowledge:** 

1. Stochastic: calculus   
   1. Brownian motion   
   2. Itos lemma   
   3. Stochastic dfiferential equation   
   4. Partial stochastic differential equations (ie black scholes)   
2. Derivative pricing   
   1. Forwards, swaps etc   
   2. Black scholes   
   3. Binomial trees   
   4. Monte carlo   
   5. Finite difference methods   
   6. Exotic options   
3. Interest rate modelling   
   1. Yield curve   
   2. Short term models (vasicek, cox-ingersoll-ross)   
   3. HJM Framework (heath-jarrow-morton)   
   4. Libor market model (LMM)  
   5. Interest rate derivatives:   
4. Risk management   
   1. VAR 

The issue with risk metrics like Maximum Potential Tail Loss (MPT) (assuming that's what you're referring to, though MPT isn't a widely used acronym in finance for risk measures, but possibly for "Mean-Predicted Tail" or "Mean-Potential Tail" in some contexts) is that they often focus primarily on extreme swings or tail risks, and might miss out on capturing other aspects of risk

2. Expected shortfoll (ES)   
   3. Stress testing   
   4. Credit riks models (merton model, creditmetrics)   
   5. Liquidity risk   
5. Portfolio management   
   1. Moden portofliot   
   2. CAPM   
   3. Arbitrage pricing model  
   4. Mean-variance optimization   
   5. Factor models (fundemental)  
6. Financial econometrics   
   1. Time sereos   
   2. GARCH models  
   3. Regression analysis   
   4. Principal component analysis   
7. Algorithmic trading and HFT   
   1. Market microstructure   
   2. Execution algorithmis (VWAP, TWAP)  
   3. Statistical arbitrage   
   4. Machine learning in trading   
8. Machine learning   
   1. Supervised & unsupervised   
   2. Neural networks   
   3. Big data analytics   
9. Fixed income   
   1. Duration and convexity   
   2. Immunization strategies   
   3. Credit spreads and default risk   
   4. Securitized and structured products 

##### additional : 

In trading systems, XML (eXtensible Markup Language) and XSLT (eXtensible Stylesheet Language Transformations) play a crucial role in managing, transforming, and exchanging data between different systems and platforms. They are often used in financial trading to ensure smooth communication between applications, integrate different formats, and facilitate automation.

Here's how XML and XSLT are used in the context of trading:

1\. **XML** in Trading

XML is a widely-used format for structuring data, making it platform-independent and easy to parse. In the trading domain, XML is commonly used for the following purposes:

* Data Interchange: Trading platforms use XML to communicate trade data, such as orders, prices, and execution details, between financial institutions, brokers, exchanges, and clients. This is because XML provides a structured, standardized way to represent data.  
* Market Data Feeds: XML is used to package real-time market data feeds (e.g., stock prices, forex rates, futures data) which are distributed to multiple clients and systems.  
* Trade Order Messages: In trading, XML is often used to format trade orders, execution reports, and confirmations for transmission to and from different systems. For example, XML can represent buy/sell orders, trade execution statuses, and trade details.  
* Risk Management: XML is used to structure reports on risk metrics like Value-at-Risk (VaR), margin reports, and credit risk assessments.  
* Trade Settlements: XML files can carry instructions for post-trade processes like clearing, settlement, and reconciliation between financial institutions.

Common XML-based standards in trading include:

* FIXML (Financial Information Exchange Markup Language): A widely used XML standard for financial information exchange, FIXML is often employed in trading platforms to transmit trade order data and execution reports.  
* FpML (Financial products Markup Language): FpML is a standard for electronic dealing and processing of over-the-counter (OTC) derivatives and other complex financial products.  
* SWIFT XML (ISO 20022): The SWIFT network uses XML for international payment and settlement messages, which are commonly used in financial institutions for global trading.

2\. **XSLT** in Trading

XSLT is a language designed for transforming XML documents into other formats (e.g., HTML, plain text, or other XML structures). In trading, XSLT can be used for several purposes:

* Transformation Between Standards: XSLT can be used to transform XML data between different standards. For example, an application might need to convert a message from FIXML to FpML or vice versa. XSLT scripts can handle this conversion.  
* Integration of Data from Multiple Sources: XSLT can be used to aggregate and format XML data coming from various market data providers, trading platforms, or financial institutions into a single unified structure, making it easier to process.  
* Custom Reporting: Trading systems generate numerous reports in XML format. XSLT allows developers to transform these XML reports into user-friendly formats such as HTML or PDF. This makes it easier to view trade performance, compliance reports, or risk metrics.  
* Middleware in Trading Platforms: XSLT can act as a middleware tool to transform and route data between different systems in a trading platform, ensuring the data is in the correct format for each system.

Benefits of Using XML and XSLT in Trading

* Interoperability: XML provides a standardized format that can be read by multiple systems, enhancing communication between trading platforms, brokers, and exchanges.  
* Flexibility: XML is extensible, which means it can easily accommodate new data structures as financial products and regulations evolve.  
* Automation: XSLT enables automation of data transformation, reducing the need for manual data reformatting between systems.  
* Consistency: Ensures consistent data representation and avoids errors caused by format discrepancies.

The Theory of Runs is a concept from statistics and probability theory that deals with the arrangement of different symbols (or objects) in a sequence. A "run" is defined as a sequence of consecutive identical symbols. For example, in a binary sequence (0s and 1s):

##### Access: 

* DACS (Data Access Control Systems) 

DACS focuses on controlling who can access specific data, files, or systems. It enforces strict rules based on roles, user identities, and data sensitivity, ensuring that only authorized personnel can view or manipulate information. It's often used in industries with stringent compliance needs (e.g., finance or healthcare).

*  EMRS (Enterprise Management Resource Systems) 

EMRS, on the other hand, is a broader system that helps manage enterprise resources, including data access, user permissions, and system operations. It integrates various business functions, offering a centralized framework to control permissions across departments and platforms.

## **Articles**: 

- Carlos Njera \- data science guide for hardware \- [link](https://www.cfauk.org/pi-listing/from-zero-to-hero---a-data-scientists-guide-to-hardware)

### 

### Words/ abbreviations

* Block trading \- executing large quantities of trades in short periods of time (liquidnet).   
* Cloud repatriation when organisations move from the online (cloud) data management more into managing this onsight.   
* Git is a distributed version control system (VCS) used to track changes in source code during software development. It allows multiple developers to collaborate, manage versions, and keep track of project history   
* Streamline \- simplified and efficient workflow.   
* dbt (data build tool) has two core workflows: building data models and testing data models. It fits nicely into the modern data stack and is cloud agnostic—meaning it works within each of the major cloud ecosystems: Azure, GCP, and AWS  
* Idiosyncratic returns (returns which are not dictated by economic performance).   
* Explicit describes something that is very clear and without vagueness or ambiguity. Implicit often functions as the opposite, referring to something that is understood, but not described clearly or directly, and often using implication or assumption  
* Synthetic skill \- ability to look at things from a different perspective as a whole and combine them to produce outputs (” is the ability to combine parts of a whole in new and different ways).  
* Complex systems:   
  * Complex systems are often referred to as “wholes that are more than the sum of their parts,” wholes whose behaviour cannot be understood without looking at the individual components and how they interact  
* Data snooping \- is a form of statistical bias manipulating data or analysis to artificially get statistically significant results.  
* Sukuk bonds are Islamic financial instruments that function similarly to conventional bonds, but they comply with Islamic law (Shariah). Instead of earning interest, Sukuk bonds represent ownership in an underlying asset, such as property or a business venture, and the bondholder receives a share of the profits generated by that asset.   
* Gtm \- go to market team, of employees that difeferes from different deparmtnets who work together for launch of a new product or service.   
* Alpha Data Platform

is a crucial tool for financial professionals aiming to harness data for enhanced decision-making, risk assessment, and performance optimization in trading and investment management. Ie bloomberg, refenitiv Eikon, Factset. (used for quant trading, investment data collection or surveillance). 

* OMM

Options  market maker 

* IBOR (investment book of records) 

Ibor integration

* Do impact analys  
  * Gather the requirements   
  * Prepare to reconcile IBOR data with other systems like ABOR (Accounting Book of Record) and CBOR (Custodian Book of Record) to ensure consistency across books.  
* IBOR (interbank offering rate) referring to the Sonia (steling overnight interest accounts).   
* Poisson jumps

refer to sudden, discrete changes in a system that follow a Poisson process, often used in financial modeling. A Poisson process models the occurrence of random events over time, where these events (or "jumps") happen independently and with a constant average rate.

* SAP

Asset Accounting in SAP system

* An FX carry trade,

also known as a currency carry trade, is a popular trading strategy in the foreign exchange (forex) market. It involves borrowing money in a low-interest rate currency and investing it in a higher-interest rate currency. The goal is to profit from the difference in interest rates between the two countries, as long as exchange rates don't fluctuate significantly. 

* Notional

"Notional" is a financial term often used to describe the total nominal or face value of a financial instrument (No Physical Exchange: Typically, the notional amount is not physically exchanged between parties. Instead, it serves as a baseline for calculating periodic payments or determining profit and loss)

* Binary: 

 compounded or consisting of or marked by two things or parts. 2\. : relating to, being, or belonging to a system of numbers having two as its base. the binary digits 0 and 1

* SMD 

SMD stands for standardized mean difference, which is a statistic used to measure the size of an intervention effect in studies relative to the variability observed in those studies. It's expressed in units of standard deviation (SD) and is often used in meta-analyses and single studies

* Longevity options 

Options that transfer into huge payout given than a selected group of people live longer than anticipated or calculated.

* Prime brokers: benefits 

Fees  
Prime brokers can charge fees for services like clearing, custody, and concierge fees. They can also earn fees by financing clients' positions and by rehypothecating their margined portfolios.  
Research  
Prime brokers often have access to extensive research that they can share with their clients, reducing research costs for the fund.  
Collateral  
Prime brokers can minimize their risk by requiring collateral when lending securities, and can also gain quicker access to funds if needed.  
Leverage  
Prime brokers can offer lines of credit to clients, which can enhance their leverage.

* Defi 

Decentralized finance,  umbrella term for peer-to-peer financial services on public blockchains, primarily Ethereum. DeFi (or “decentralized finance”) is an umbrella term for financial services on public blockchains, primarily Ethereum.

* Pari Pasu 

In finance, the term pari-passu can refer to loans, bonds, or classes of shares that have equal rights of payment or equal seniority. Pari-passu can describe any instance where two or more items can claim equal rights as the other.

* Dendogram

A dendrogram is a branching diagram that represents the relationships of similarity among a group of entities.

* Moores law 

Moore's Law is the observation that the number of transistors in an integrated circuit (IC) roughly doubles every two years, with minimal cost increase.

\*\*\*\*\*\* markov models”

* A flash crash

 is a type of stock market crash, in which prices plummet then rebound rapidly. Flash crashes are typically attributed to high-frequency trading, which enables the automatic buying and selling of securities in large volumes.\>\>\> and how to act on those for longer term (and vix scenario too).

* What are asymmetric returns?

Asymmetric returns happen when a strategy gains more in good markets than it loses in bad ones.

* Asics- application specific integrate cricruits   
* Парсинг новостей \- aggregation of news: автоматизированный сбор и структурирование информации с сайтов при помощи программы или сервиса  
* CSS: 

Cascading Style Sheets (CSS) is a stylesheet language used to describe the presentation of a document written in HTML or XML. 

CSS gives developers the ability to change the linear layout of a page — the order of elements on a Web page when all styles and formatting are removed — without altering its visual layout.

* ISV \- 

An ISV (independent software vendor) makes and sells software products that run on one or more computer hardware or operating system (OS) platforms.

* Rolling cumulative standard deviation/ rolling returns: 

Simply rolling the figues across a period of time (ie taking the last ⅗ years of returns and finding an average)

* **SSRS** stands for **SQL Server Reporting Services**. It’s a Microsoft tool used for creating, managing, and deploying reports based on data stored in SQL Server databases.

## \* Archive: 

![][image21]

* TCP (Transmission Control Protocol) and UDP (User Datagram Protocol) are two fundamental network protocols used for transmitting data over the internet and other networks. Both operate on top of the Internet Protocol (IP) but differ significantly in terms of features, reliability, and use cases.  
* "Et al." is an abbreviation for the Latin phrase et alia which means "and others"  
* Time management: 

![][image22]  
![][image23]  
∂ – the first derivative

* Logarithm: 

A **logarithm** is the inverse operation of exponentiation. If ax=ba^x \= bax=b, then the logarithm of bbb with base aaa is xxx, written as log⁡a(b)=x\\log\_a(b) \= xloga​(b)=x. (simplified multiplication). 

* Likelikyhood of stock going down \- ![][image24]  
* ![][image25]  
* Marex platform: 

Marex is a diversified global financial services platform, specializing in providing market access, liquidity, and infrastructure services across energy, commodities, and financial markets. Their platform offers trading, clearing, price discovery, and risk management tools.

* ![][image26]  
* Furstenberg's correspondence principle is a mathematical principle that states that combinatorial statements can be transferred into statements about measure-preserving systems.  
* inferential statistics: 

This involves using estimation and hypothesis testing to understand the population characteristics, test theories, and make informed decision

# ![][image27]![][image28]

* Tail Dependence Coefficient: 

Measures the strength of dependence in the tails. Common methods include the Chen and Fan (2006) tail dependence coefficient and Bivariate Copula Models.

* Follow the sun model: 

In trading when you are receiving the book from the location where the sun has set and picking it up where the sun is rising (Asia, Europe, America, Asia). 

* Note: if the SME loans increase (specific example is when they increase before interest rate cuts), especially across SME loans providers, this would indicate economy is positively inclined to recover (usually these are short term loans with variable structure aimed at only providing cash for operating cash or short-term investing needs).  A good macro indicator. For large businesses it is harded to see this, alos they can borrow differently and have varying capital strcutes (ie highly leveraged, low debt /high cash, etc, and are borrowing simply cause its tax efficient).   
  


### Source files: 

1\. Portfolio Management

* **Source Files:**  
  * **Performance Reports:** Excel spreadsheets or PDFs summarizing portfolio performance metrics.  
  * **Market Data:** CSV files with historical price data for stocks, bonds, and other assets.  
  * **Risk Analysis Reports:** Documents analyzing risk metrics (e.g., Value at Risk).

2\. Risk Management

* **Source Files:**  
  * **Risk Models:** Excel files or specialized software outputs that contain risk calculations.  
  * **Scenario Analysis Reports:** Word or PDF files documenting various risk scenarios.  
  * **Stress Test Results:** Data files with stress test outcomes and assumptions.

3\. Compliance and Regulatory Reporting

* **Source Files:**  
  * **Regulatory Filings:** XML, CSV, or PDF files containing required regulatory data.  
  * **Audit Trails:** Logs in CSV or database formats to track compliance activities.  
  * **Policy Documents:** Word documents detailing compliance policies and procedures.

4\. Investment Research

* **Source Files:**  
  * **Research Reports:** PDF or Word documents summarizing investment research and recommendations.  
  * **Financial Models:** Excel files with forecasts, valuations, and sensitivity analyses.  
  * **Market Analysis Data:** CSV or Excel files containing data on market trends and economic indicators.

5\. Asset Valuation

* **Source Files:**  
  * **Valuation Models:** Excel files that include discounted cash flow (DCF) analyses and comparable company analyses.  
  * **Market Comparables:** Spreadsheets with comparable company metrics and multiples.  
  * **Appraisal Reports:** PDF files documenting asset valuations and methodologies used.

6\. Client Reporting

* **Source Files:**  
  * **Client Statements:** PDFs or Excel files detailing client portfolios and performance.  
  * **Presentation Decks:** PowerPoint files for client meetings summarizing performance and strategies.  
  * **Customization Templates:** Excel or Word templates used for generating customized reports.

7\. Trading Operations

* **Source Files:**  
  * **Order Management Data:** Files containing trade orders, execution reports, and transaction records.  
  * **Trade Reconciliation Reports:** Spreadsheets comparing trade records across different systems.  
  * **Market Data Feeds:** Real-time or historical data files used for executing trades.

8\. Financial Planning

* **Source Files:**  
  * **Financial Models:** Excel files used for scenario planning and forecasting future cash flows.  
  * **Client Profiles:** Database files containing client financial information and objectives.  
  * **Plan Documents:** Word or PDF files outlining financial plans and investment strategies.

## Quotes 

* Boys use copulas and increasingly opaque and untestable \*techniques\*.   
* DisAgreemnt is healthy \- you come to learn more in such a scenario and better understand the requirements.   
* Inflationary debt destruction (ie tenant paying against my mortgage). Self liquiding debt 

Is what builds welf 

Men use volatility and correlations.

- For smile/deriv hedging (with lower expiration dates), you can choose the mid day prices instead of the close end of day:   
  - **High-frequency adjustments** (e.g., delta hedging).  
  - **Volatility analysis** for derivatives.  
  - **Stress testing** for extreme price moves or gaps.  
- 

## **Taxes;** 

#### IR35 treatment: 

 If a contractor is deemed to be “inside IR35,” it means that for tax purposes, they are considered an employee. Outside is better:   
Example of a 50k salary.   
**Inside IR35**: **£38,044**  
**Outside IR35**: **£46,823.25**  
\>\>\>you re registered with employer so they are hiring organisation you own and you receive dividends from it 

[image1]: <>

[image2]: <>

[image3]: <>

[image4]: <>

[image5]: <>

[image6]: <>

[image7]: <>

[image8]: <>

[image9]: <>

[image10]: <>

[image11]: <>

[image12]: <>

[image13]: <>

[image14]: <>

[image15]: <>

[image16]: <>

[image17]: <>

[image18]: <>

[image19]: <>

[image20]: <>

[image21]: <>

[image22]: <>

[image23]: <>

[image24]: <>

[image25]: <>

[image26]: <>

[image27]: <>

[image28]: <>

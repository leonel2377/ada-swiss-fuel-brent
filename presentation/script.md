# Presentation script

About 15 minutes in all. The spoken text is about 1,500 words, close to 12 minutes at a calm pace. Pausing on each of the five figures brings it to about 15 minutes. Record yourself, on camera or as a voice-over of the figures in `figures/`. The course asks for your presentation, so this text is the script, not the recording.

The paper is `paper/main.pdf`. The figures appear in this order: prices, geopolitical risk against Brent, pass-through coefficients, forecast errors, petrol in the test window.

## Opening (about 1 minute)

This project asks how Swiss petrol and diesel prices follow Brent. The prices are the consumer-price indices of the Federal Statistical Office. Brent is converted into francs. The sample is monthly, from January 2006 to December 2025.

I want three answers. How large is the pass-through, and how many months does it take? Does the franc–dollar rate matter once Brent is already in francs? And does anything else help: the geopolitical risk index, or a non-linear model?

## Data (about 3 minutes)

Petrol and diesel exist in the statistical-office file from December 2005. The indices equal 100 in December 2020. The file is in the repository, under the OPEN-BY licence.

Brent is the Energy Information Administration series on FRED, in dollars per barrel. The exchange rate is the Federal Reserve noon rate, francs per dollar, also from FRED. Both are daily. I average the quoted days in each month. Brent in francs is the product of those two monthly means. Missing days are weekends and holidays. In the estimation sample, no month is entirely missing.

The geopolitical risk index is the recent index of Caldara and Iacoviello. It counts newspaper articles on war, terror and nuclear tension, and it is scaled so that 1985 to 2019 equals 100. I also use their Switzerland-specific index. The file runs past the fuel data, into 2026. The common sample stops in December 2025, because that is the last month in the fuel file.

Show the first figure. Petrol, diesel and Brent in francs are rebased to December 2005. Brent moves more than the retail indices in 2008, in 2014 to 2016, and in 2022. The retail lines follow the direction and absorb a fraction. Part of that gap is mechanical: excise duty is a franc amount per litre, so a one-percent oil move is a smaller percent move at the pump. I do not observe the tax path, so I do not separate tax from margin.

The dashed line is January 2022. Everything before that is the training sample, 192 months. The last 48 months are held out, including the energy spike.

## Method (about 3 minutes)

I work in monthly log changes, so a coefficient is an elasticity. An augmented Dickey–Fuller test does not call the log of Brent in francs stationary at five percent. The log changes are stationary. The forecast I care about is a change, not a level, so the regressions are in changes.

The linear model is a distributed lag of the fuel change on Brent in francs, from the same month back to at most six months. The lag length is chosen on the training sample by the Akaike criterion. Standard errors are Newey–West with six lags, computed after the lag is chosen.

I then ask two nested questions, at that same lag length. First, Brent in dollars and the exchange rate entered separately. Second, the geopolitical risk index added next to Brent. A random forest sees the same Brent lags and nothing else: three hundred trees, depth three, at least ten observations in a leaf, seed 42. It is allowed to treat rises and falls differently. It is not given more information than the line.

Two scores are reported on 2022 to 2025. The nowcast uses the current month’s oil change. That change is known when the month is over, which is also when the price index is known. The forecast uses only the previous month.

## Pass-through (about 3 minutes)

The criterion chooses one lag for both fuels. A longer lag raises the R-squared only a little, from about 0.56 to about 0.59 for petrol, and the criterion gets worse.

Show the coefficient figure. For petrol, the same-month elasticity is 0.09 and the next month is 0.15. For diesel, 0.07 and 0.14. All four are distinguishable from zero. The sum is 0.24 for petrol and 0.21 for diesel. A one-percent rise in Brent in francs lines up with a rise of about a quarter of a percent in the petrol index over two months. The larger piece arrives one month later. This is not a long-run elasticity, and it is far from one.

Splitting the dollar price from the exchange rate does not help. The dollar coefficients match the franc coefficients. The exchange-rate coefficients are smaller. One of them, diesel at a one-month lag, would be called significant on its own. The model that contains the extra terms is still worse by the Akaike criterion, by about 3.5 points for petrol and 4 points for diesel. The franc price of Brent is enough.

## Risk and the forest (about 4 minutes)

Show the figure with Brent and the risk index. Both spike in 2022. That common year is not a common month. On the training sample, the correlation between the monthly change in the risk index and the monthly change in Brent is about 0.01. The correlations with petrol and diesel are the same size. Including 2022 barely moves them.

The index alone forecasts no better than predicting a zero change. Added to Brent, its coefficients are small and insignificant, and the criterion gets worse by about 3 points. The Swiss index does the same. On the test window, adding it changes the error in the third digit. I do not treat that as a finding. If geopolitical risk reaches Swiss pump prices in these data, it does so through Brent.

Show the bar chart of forecast errors. Predicting no change gives a root mean squared error of about 0.030 for petrol and 0.027 for diesel. The linear lag cuts that to 0.023 and 0.021. Adding the current month cuts it further, to 0.020 and 0.019.

The forest does not win cleanly. For petrol, with the current month included, the error falls from 0.0200 to 0.0188. For diesel it rises from 0.0189 to 0.0193. With only the lagged oil change, the forest is slightly better for both, and the gaps are in the fourth digit of the error. The forest puts most of its importance on the previous month’s Brent change, which is the same lag the linear model finds larger.

Show the last figure. Over 2022 to 2025 the line and the forest track each other. Both follow the direction of the large petrol moves and both shrink them. The correlation between the actual petrol change and the linear nowcast is 0.79. A pass-through of about a quarter should shrink the moves. That is what the picture shows.

## What the test window is doing (about 2 minutes)

The held-out years are not a quiet check. In 2022 Brent in francs jumps and then falls, and the retail indices move with it, by less. A model fitted only on 2006 to 2021 still points the right way through that spike. It does not catch the size of the biggest months. That is visible on the last figure: the black line, the actual petrol change, has taller peaks than either forecast. The blue line and the orange line sit on top of each other. If there were a strong asymmetry, the orange line would pull away when the oil change is positive and stay closer when it is negative. It does not.

I would not claim from this that rockets and feathers are false. Those papers use weekly, often pre-tax, prices. A monthly index can average a fast rise and a slow fall into one bar. What I can claim is that, at the frequency of the Swiss index, a linear lag already uses what the oil price has to say.

## How to reproduce it (about 1 minute)

From the repository root, the order is the download script, then the cleaning notebook, then the model notebook, then the figure notebook. The seed is 42. The forest uses one worker, so the seed fixes the fit. The number tables in the paper are written by the figure notebook, not typed in. On the laptop I used, an Intel i7 with 16 gigabytes of memory, cleaning, modelling and figures together take well under a minute once the data are downloaded. The download itself depends on FRED and on the geopolitical-risk site.

## Close (about 1 minute)

Swiss petrol and diesel follow Brent quickly and incompletely. One lag is enough. The exchange rate does not need its own terms once Brent is in francs. The geopolitical risk index does not add a second monthly channel. A random forest on the same lags is not a better forecast in a way that survives both fuels.

The limits are the limits of a monthly consumer-price index. It is not a station price net of tax, and a weekly asymmetry can be averaged away inside the month. Those limits do not rescue the extra variables. On these data, Brent in francs, at one lag, is the model.

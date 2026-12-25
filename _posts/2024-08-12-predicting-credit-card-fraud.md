---
layout: portfolio
title: "Predicting Credit Card Fraud"
date: 2024-08-12
categories: projects
---
<div class="reading">
<div class="label">Personal project · August 2024</div><h1>Predicting credit card fraud</h1>
<style>
.fraud-box{margin:26px 0;padding:clamp(16px,4vw,30px);background:#e3eee4;border-radius:18px;font-variant-numeric:tabular-nums}
.fraud-box figcaption{font-weight:700;margin-bottom:16px}
.fraud-bar{height:18px;background:#007160;border-radius:8px;overflow:hidden;display:flex}
.fraud-bar span{background:#c15a32}
.fraud-key{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:8px;font-size:15px}
.fraud-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.fraud-grid div{border-radius:12px;padding:14px;background:#faf9f4;font-size:15px}
.fraud-grid .error{background:#f8dfcb}
.fraud-grid b{display:block;font:clamp(22px,4vw,34px) Georgia,serif}
</style>
<p>My first classifier was <strong>99.88% accurate</strong>. It still missed 195 fraudulent transactions and flagged 116 legitimate purchases. Those two mistakes have different consequences for the people using a card and the team reviewing alerts.</p>
<p>I wanted to know how many fraudulent payments a model could catch and how often its alerts would be worth investigating.</p>
<h2>What would happen if we approved everything?</h2>
<p>I started with one million transactions. Each had a fraud label and seven features, with no missing values. Approving every transaction would get 91.26% of the decisions right while missing every fraud.</p>
<figure class="fraud-box">
<figcaption>How the million transactions break down</figcaption>
<div class="fraud-bar" aria-hidden="true"><span style="width:8.7403%"></span></div>
<div class="fraud-key"><span style="color:#883a18">87,403 frauds · 8.74%</span><span>912,597 legitimate · 91.26%</span></div>
</figure>
<h2>What made a purchase stand out?</h2>
<p>A $200 purchase might be routine for someone whose usual purchase is $200. For someone whose median purchase is $20, it’s ten times their usual amount. The dataset captures that difference as a ratio.</p>
<p>I also looked at distance from home and from the previous transaction, whether the retailer was familiar, and whether the payment involved a chip, a PIN or an online order.</p>
<p>I plotted the distributions and correlations, then used linear regression to explore how these signals related to fraud. With the other features held constant, larger purchase ratios and online orders were associated with higher fraud rates. PIN use was associated with a lower rate. These patterns describe this sample and don’t establish cause and effect.</p>
<h2>How well did similar transactions predict fraud?</h2>
<p>I used a method called k-nearest neighbours (KNN). It finds the three most similar transactions in the training data and lets the majority vote. I standardized the features so large distance values wouldn’t overwhelm smaller inputs like the chip indicator.</p>
<p>A random split put roughly 75% of the records into training. Here’s what happened on the remaining 251,211 transactions.</p>
<figure class="fraud-box">
<figcaption>KNN test results · 311 incorrect decisions</figcaption>
<div class="fraud-grid">
<div><b>21,915</b>Frauds caught</div><div><b>228,985</b>Legitimate payments cleared</div>
<div class="error"><b>195</b>Frauds missed</div><div class="error"><b>116</b>False alarms</div>
</div></figure>
<p><strong>Recall was 99.12%.</strong> The model caught 21,915 of the 22,110 actual frauds. That leaves about nine missed cases for every 1,000 frauds.</p>
<p><strong>Precision was 99.47%.</strong> Of the 22,031 alerts a review team would receive, 116 involved legitimate payments. That’s about five false alarms per 1,000 alerts.</p>
<h2>Did a random forest do better?</h2>
<p>I tried a second approach. I kept all 87,403 frauds and randomly selected the same number of legitimate transactions. I then trained a random forest, a collection of decision trees that vote on the classification.</p>
<figure class="fraud-box">
<figcaption>Share of fraud in each test set</figcaption>
<div class="fraud-key"><span>KNN · original mix</span><b>8.80%</b></div>
<div class="fraud-bar" aria-hidden="true"><span style="width:8.80%"></span></div>
<div class="fraud-key"><span>Random forest · balanced sample</span><b>49.95%</b></div>
<div class="fraud-bar" aria-hidden="true"><span style="width:49.95%"></span></div>
<div class="fraud-key"><span style="color:#883a18">Orange represents fraud</span><span>Green represents legitimate payments</span></div>
</figure>
<p>The random forest caught all 21,828 frauds and raised just one false alarm across 43,702 test transactions. That’s 99.998% accuracy. But I changed both the model and the mix of transactions it saw. The test sets answer different questions, so these results can’t tell us which model would perform better on the same payments.</p>
<h2>What I’d test next</h2>
<p>I’d set aside one test set before any preprocessing and use it for both models. In the original notebook, I standardized the data before splitting it, so the KNN test records influenced the scale. I’d fit the scaler on training records alone and limit undersampling to training too.</p>
<p>Then I’d compare how many frauds each model catches at the same daily review limit. When fraud is rare, even a small false alarm rate can fill the queue. <a href="/#work">Try the calculator</a> to see how that works in a separate, hypothetical scenario with 170 frauds per 100,000 payments.</p>
<div class="links"><a href="https://nbviewer.org/github/lizsyeo/credit_card_fraud/blob/main/credit_card_fraud_code.ipynb">Notebook ↗</a><a href="https://github.com/lizsyeo/credit_card_fraud">Source code ↗</a></div>
<div class="links"><a href="/">← Home</a></div>
</div>

# Business Distress Predictor

An educational web app that flags possible financial distress (bankruptcy) one year ahead.

**Try it:** https://business-distress-predictor-813.streamlit.app

<img width="900" height="1190" alt="app-form" src="https://github.com/user-attachments/assets/4a389aec-e67d-44c8-a6ad-6dafe897ddde" />
<img width="900" height="443" alt="app-result" src="https://github.com/user-attachments/assets/6b171f27-947b-4a71-ad43-360b87a7b7d2" />

## Research question

How can historical financial data and machine learning be used to identify businesses at risk of financial distress?

## How it works

1. You enter one year of business figures, plus last year's sales.
2. The app calculates 10 financial ratios.
3. A random forest model gives a score. A score of 0.10 or above raises a warning.

## Data

[Polish Companies Bankruptcy](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data), UCI Machine Learning Repository (CC BY 4.0). This project uses the 5th-year file: 5,910 records, 410 of them bankrupt. Blank values were filled with the middle value (median) of the learning data, and only 10 of the 64 ratios are kept.

## Method

- 80% of the data was used for learning and 20% was held back for a final test.
- Logistic regression and random forest were compared using five-fold cross-validation (practice tests).
- The warning line and the 10 ratios were chosen using the learning data only.

## Results on the held-back data

| Measure | Result |
|---|---|
| Bankruptcies caught | 62 of 82 (76%) |
| Non-bankrupt companies wrongly flagged | 124 of 1,100 (11%) |
| Warnings that were correct | 62 of 186 (33%) |
## Experiment: how far ahead can it warn?

I predicted the model would catch more bankruptcies one year ahead than two or three years ahead.

| How far ahead | Bankruptcies caught | False alarms |
|---|---|---|
| 1 year | 79% | 13% |
| 2 years | 62% | 13% |
| 3 years | 53% | 10% |

The prediction was supported: fewer bankruptcies were caught further ahead. A possible reason is that warning signs are weaker earlier on, but this test does not prove it.

These are practice-test (cross-validation) results. The 10 ratios were chosen using the one-year data, which may favor that result. The app itself only predicts one year ahead.

## Limits

- The data covers Polish manufacturers from about 2000 to 2013, not only small businesses.
- It records bankruptcy, which is just one form of financial distress.
- Most warnings are false alarms, and some bankruptcies are missed.
- The "Things to review" list comes from simple rules, not from the model.
- This is not financial advice.

## Use of AI

I built this project with help from Claude, an AI assistant, which wrote the code and drafted this description. I ran the analysis, tested the app and deployed it.

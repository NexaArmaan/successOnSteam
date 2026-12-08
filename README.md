# Beyond Playtime: Does Playing More Mean Enjoying More?

### A Data Science Analysis of Player Engagement and Satisfaction on Steam

**CSC 366 – Principles of Data Science | Fall 2026**  
**Farmingdale State College**

**Group 4:** Armaan Arora, Shil Patel, D'Angelo Prepetit, Timothy Bas

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat&logo=jupyter&logoColor=white)
![Steam](https://img.shields.io/badge/Steam-000000?style=flat&logo=steam&logoColor=white)

> A game that keeps you playing isn't necessarily a game that keeps you happy.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Research Question](#research-question)
- [Target Audience and Significance](#target-audience-and-significance)
- [Research at a Glance](#research-at-a-glance)
- [Data Sources](#data-sources)
- [Dataset and Collection Methodology](#dataset-and-collection-methodology)
- [Data Cleaning and Preprocessing](#data-cleaning-and-preprocessing)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Statistical Analysis](#statistical-analysis)
- [The 100+ Hour Paradox](#the-100-hour-paradox)
- [Machine Learning](#machine-learning)
- [Conclusion](#conclusion)
- [Research Limitations](#research-limitations)
- [Project Structure](#project-structure)
- [Technologies and Libraries](#technologies-and-libraries)
- [Installation and Setup](#installation-and-setup)
- [Team Responsibilities](#team-responsibilities)
- [References and Documentation](#references-and-documentation)

---

## Project Overview

Does spending more time playing a video game necessarily mean that a player enjoys it more?

Video games are designed to keep players engaged, and playtime is often used as an indicator of a game's success. However, spending hundreds of hours playing a game does not always mean that a player is satisfied with their experience.

Some players invest significant amounts of time in games but ultimately leave negative reviews.

Our project explores this relationship using real Steam game data. By combining individual player reviews, gameplay hours, game genres, and gameplay characteristics, we investigate whether higher engagement is associated with greater player satisfaction.

We are particularly interested in the **playtime–satisfaction paradox:** why do some players spend hundreds or even thousands of hours playing games they do not recommend?

Rather than examining what makes a game commercially successful, our research focuses on player behavior, engagement, and recommendations across different types of games.

---

## Research Question

**How does the amount of time players spend playing Steam games relate to their likelihood of recommending them, and how does this relationship differ across genres and gameplay styles? Additionally, what patterns can be identified among players who spend significant amounts of time playing games but leave negative reviews?**

Our research investigates four main questions:

1. Are players with more gameplay hours more likely to leave positive reviews?
2. Does the relationship between playtime and recommendations differ across game genres and gameplay styles?
3. How common are negative reviews among players with 100 or more hours of gameplay, and what do those players complain about?
4. Can playtime and game characteristics help predict whether a player will recommend a game?

**Note:** Steam recommendations are used as a measurable proxy for player satisfaction. They do not directly measure a player's emotional happiness or enjoyment.

---

## Target Audience and Significance

Our research primarily benefits gaming recommendation platforms, gamers, and researchers studying player behavior.

| Audience | Practical Significance |
|---|---|
| Gaming recommendation platforms | Understand the limitations of using playtime as an indicator of player satisfaction. |
| Gamers and consumers | Interpret gameplay statistics and reviews more meaningfully when making purchasing decisions. |
| Gaming researchers | Better understand the relationship between engagement, satisfaction, and player behavior. |
| Game developers | Recognize that retaining players does not necessarily mean keeping them satisfied. |

Gaming platforms may benefit from considering multiple indicators of player satisfaction rather than relying on engagement alone.

Although this project does not implement a recommendation system, its findings provide insights that could inform the design and evaluation of such systems.

---

## Research at a Glance

| Metric | Result |
|---|---:|
| Original game catalog | 200 games |
| Games selected for individual review analysis | 28 |
| Individual reviews collected | 6,999 |
| Reviews used in combined analysis and ML | 6,998 |
| Overall positive recommendation rate | 78.4% |
| Reviews with 100+ hours played | 916 |
| Negative reviews with 100+ hours | 133 |
| Negative rate among 100+ hour reviewers | 14.5% |
| Chi-square significance | p < 0.001 |
| Cramér's V | 0.197 |
| Best ROC-AUC on familiar games | 0.730 |
| Best ROC-AUC on unseen games | 0.605 |

### Key Takeaways

- Positive recommendation rates increase with playtime but level off around 85% after approximately 10 hours.
- High playtime does not guarantee a positive recommendation.
- Long-time negative reviewers frequently mention updates, changes to games, developers, and monetization.
- Game characteristics improve recommendation prediction for familiar games but do not reliably improve prediction for unseen games.
- Playtime is useful, but insufficient as a standalone measure of player satisfaction.

---

## Data Sources

Our project collects data directly from public APIs rather than using a prebuilt dataset.

| Source | Data Collected | Purpose |
|---|---|---|
| SteamSpy API | Estimated owners, game tags, popularity statistics, developer and publisher information | Game characteristics and background information |
| Steam Store API | Genres, categories, release dates, prices, descriptions | Game metadata and gameplay classifications |
| Steam User Reviews API | Individual reviews, playtime at review, recommendation status, review dates and text | Main player engagement and satisfaction analysis |

### API References

- [SteamSpy API](https://steamspy.com/api.php)
- [Steam Store API](https://store.steampowered.com/api/appdetails)
- [Steam User Reviews API](https://partner.steamgames.com/doc/webapi/IUserReviewsService)

The individual review collector uses the public Steam User Reviews API and does not require a Steam API key.

---

## Dataset and Collection Methodology

### Game Selection

Our original dataset consists of **200 Steam games**, sampled from three SteamSpy catalog pages representing different estimated ownership levels.

- **Page 0:** Higher-ownership games
- **Page 10:** Mid-tier games
- **Page 30:** Lower-ownership games

A fixed random seed (`42`) was used to make the original game selection reproducible.

For the individual review analysis, we selected 28 games from the original dataset based on review availability, with a target of collecting up to 300 reviews per game.

The collector supports pagination, request retries, and per-game progress saving.

### Individual Review Dataset

Data collection was completed in November 2026.

| Metric | Value |
|---|---:|
| Individual reviews collected | 6,999 |
| Positive recommendations | 5,483 |
| Negative recommendations | 1,516 |
| Reviews with 100+ hours | 916 |
| Positive reviews with 100+ hours | 783 |
| Negative reviews with 100+ hours | 133 |
| Negative reviews with 500+ hours | 33 |
| Duplicate review IDs | 0 |
| Missing playtime values | 1 |

One review with missing playtime was excluded from the combined EDA and ML analysis, leaving 6,998 usable reviews.

### Research Workflow

```mermaid
flowchart TD
    A[SteamSpy API] --> D[Raw Game Data]
    B[Steam Store API] --> D
    C[Steam User Reviews API] --> E[Individual Player Reviews]
    D --> F[Game Data Cleaning]
    E --> G[Review Data Cleaning]
    F --> H[Merge Using Steam App IDs]
    G --> H
    H --> I[Exploratory Data Analysis]
    H --> J[Statistical Testing]
    H --> K[Machine Learning]
    H --> L[Review Text Analysis]
    I --> M[Research Findings]
    J --> M
    K --> M
    L --> M
    M --> N[Conclusion]
```

---

## Data Cleaning and Preprocessing

Data collected from multiple APIs required cleaning and standardization before analysis.

### Game Data Cleaning

Game-level cleaning included:

- Handling missing and incomplete values.
- Checking for duplicate game records.
- Standardizing game metadata and numerical values.
- Processing genres, categories, prices, and SteamSpy tags.
- Preparing gameplay characteristics for further analysis.

### Individual Review Cleaning

Review-level cleaning included:

- Checking for duplicate recommendation IDs.
- Converting gameplay minutes into hours.
- Converting Unix timestamps into readable dates.
- Standardizing recommendation values.
- Investigating unusually high playtime observations.
- Creating playtime categories.

Legitimate high-playtime observations were retained because they are particularly important to our research question.

### Playtime Categories

| Category | Hours Played |
|---|---|
| Very short | 0–2 hours |
| Short | 2–10 hours |
| Moderate | 10–50 hours |
| Long | 50–100 hours |
| Very long | 100+ hours |

### Data Integration

The cleaned individual reviews were merged with game-level characteristics using the unique Steam App ID (`appid`).

One reviewed game was missing from the cleaned Steam Store table, so its required gameplay metadata was recovered from the original data.

The final merged dataset contained:

- 6,998 individual reviews
- 28 unique games
- No duplicate review IDs
- No unmatched game records

All original collected data remains available in `data/raw/` for reproducibility.

### Notebook References

- [Game Data Cleaning](notebooks/01_game_cleaning.ipynb)
- [Individual Review Cleaning](notebooks/02_review_cleaning.ipynb)
- [Combined Data Analysis](notebooks/03_eda_statistics.ipynb)

---

## Exploratory Data Analysis

### 1. Distribution of Player Playtime

![Distribution of Player Playtime](figures/playtime_distribution_0_100.png)

*Distribution of review-time gameplay hours between 0 and 100 hours.*

The playtime distribution is heavily right-skewed. Many reviews come from players with relatively short gameplay durations, while some players have invested hundreds or thousands of hours.

The existence of extremely high playtime values is one reason we use median playtime alongside averages and apply a logarithmic transformation during machine learning.

The visualization is restricted to the first 100 hours for readability; higher-playtime observations remain in the analysis.

---

### 2. Positive vs. Negative Reviews by Playtime

![Positive vs Negative Reviews](figures/review_counts_by_playtime.png)

The 2–10 hour and 10–50 hour groups contain the largest numbers of reviews in our sample.

Every playtime group contains more positive reviews than negative reviews.

However, raw review counts alone are insufficient for comparing satisfaction because the playtime categories contain different numbers of observations.

For that reason, we also examine the percentage of positive recommendations within each group.

---

### 3. Does More Playtime Mean More Positive Recommendations?

![Positive Recommendation Rate by Playtime](figures/recommendation_rate_by_playtime.png)

| Playtime Group | Total Reviews | Positive | Negative | Positive Rate |
|---|---:|---:|---:|---:|
| 0–2 hours | 1,317 | 834 | 483 | 63.3% |
| 2–10 hours | 2,267 | 1,741 | 526 | 76.8% |
| 10–50 hours | 1,959 | 1,668 | 291 | 85.1% |
| 50–100 hours | 539 | 457 | 82 | 84.8% |
| 100+ hours | 916 | 783 | 133 | 85.5% |

### Interpretation

Positive recommendation rates increase substantially between the first two playtime categories and the 10–50 hour category.

However, after approximately 10 hours, the positive recommendation rate remains around 85%.

This suggests that the relationship between playtime and recommendations is not continuously increasing. Additional gameplay hours beyond a certain point do not necessarily correspond to greater satisfaction.

---

### 4. Genres and Gameplay Characteristics

![Recommendations by Game Context](figures/recommendations_by_game_context.png)

We investigated whether the relationship between playtime and recommendations differs depending on game characteristics.

Features examined include:

- Primary genre
- Multiplayer availability
- Single-player gameplay
- Story-rich characteristics
- Free-to-play status

### Positive Recommendation Rates by Gameplay Style

| Playtime | Multiplayer | Single-player Only |
|---|---:|---:|
| 0–2 hours | 66.0% | 62.1% |
| 2–10 hours | 80.3% | 75.6% |
| 10–50 hours | 85.2% | 85.1% |
| 50–100 hours | 85.9% | 83.8% |
| 100+ hours | 87.5% | 82.4% |

Multiplayer and single-player-only games generally follow similar patterns.

Story-rich games demonstrate a stronger association between playtime and recommendations.

Only 34.4% of reviews from players with under two hours in story-rich games were positive, compared with 72.2% for non-story-rich games.

Roguelike games in our sample maintained relatively high recommendation rates across playtime categories.

These findings suggest that playtime should be interpreted alongside the type of gaming experience being evaluated.

However, because several genres contain only a small number of sampled games, these observations should not be generalized to entire genres.

---

## Statistical Analysis

Statistical tests were conducted to determine whether the relationships observed during exploratory analysis were statistically significant and to measure the strength of those relationships.

### 1. Chi-Square Test of Independence

**Null hypothesis (H0):** Playtime category and recommendation status are independent.

**Alternative hypothesis (H1):** Playtime category and recommendation status are associated.

| Statistic | Result |
|---|---:|
| Sample size | 6,998 |
| Chi-square statistic | 272.44 |
| Degrees of freedom | 4 |
| p-value | 9.52 × 10⁻⁵⁸ |
| Cramér's V | 0.197 |

The chi-square test produced a p-value significantly below 0.05.

Therefore, we reject the null hypothesis under the test's assumptions.

This indicates a statistically significant association between playtime category and recommendation status in our sample.

However, Cramér's V of approximately 0.20 indicates a modest association rather than a strong one.

Because reviews are clustered within individual games, the pooled chi-square result should be interpreted alongside the within-game analysis below.

---

### 2. Mann–Whitney U Test

Since gameplay hours are heavily right-skewed, a non-parametric Mann–Whitney U test was used to compare playtime distributions between positive and negative reviewers.

| Recommendation | Median Playtime |
|---|---:|
| Positive | 11.4 hours |
| Negative | 5.4 hours |

**p-value:** 4.58 × 10⁻⁵⁶

Positive reviewers generally had higher gameplay hours than negative reviewers in the collected sample.

---

### 3. Within-Game Statistical Analysis

An additional analysis was performed to determine whether the relationship between playtime and recommendations remained present when comparing reviewers of the same game.

For each eligible game, reviewers were separated into shorter-playing and longer-playing groups based on that game's median playtime.

A Wilcoxon signed-rank test was then used to compare recommendation rates.

| Finding | Result |
|---|---:|
| Games eligible for comparison | 26 |
| Higher positive rate among longer-playing reviewers | 23 |
| Lower positive rate among longer-playing reviewers | 2 |
| Equal positive rates | 1 |
| Median increase in positive rate | 10.7 percentage points |
| p-value | 0.0000286 |

The relationship between playtime and positive recommendations therefore remains visible within most individual games in our sample.

This provides stronger evidence than simply comparing reviews across different games.

### Overall Statistical Finding

Playtime is statistically associated with recommendation status, but the relationship is not strong enough to treat playtime as a complete measure of player satisfaction.

Statistical significance does not establish causation.

---

## The 100+ Hour Paradox

One of the main objectives of our research was to investigate players who spent significant amounts of time playing a game but still left negative recommendations.

### Long-Time Review Statistics

| Metric | Value |
|---|---:|
| Reviews with 100+ hours | 916 |
| Positive recommendations | 783 |
| Negative recommendations | 133 |
| Positive recommendation rate | 85.5% |
| Negative recommendation rate | 14.5% |
| Negative reviews with 500+ hours | 33 |

### Negative Recommendation Rate

| Playtime | Negative Rate |
|---|---:|
| Under 100 hours | 22.7% |
| 100+ hours | 14.5% |

Long-time reviewers are generally less likely to leave negative recommendations than shorter-playing reviewers.

However, the presence of 133 negative reviews from players with more than 100 hours demonstrates that high engagement does not guarantee satisfaction.

---

### What Frustrates Long-Time Players?

![Complaint Themes Among Long-Time Negative Reviewers](figures/long_time_complaint_themes.png)

We used keyword-based review text analysis to identify recurring complaint themes in negative reviews.

Negative reviews from players with 100 or more hours were compared against negative reviews from players with fewer than 100 hours.

| Complaint Theme | Under 100 Hours | 100+ Hours |
|---|---:|---:|
| Updates, patches or mods | 5.9% | 21.8% |
| Game got worse over time | 13.7% | 24.8% |
| Developer, company or money | 21.7% | 40.6% |
| Bugs, crashes or performance | 25.9% | 34.6% |
| Boring, repetitive or empty gameplay | 16.9% | 19.5% |

These percentages represent the share of negative reviews containing keywords associated with each theme.

A review can contain multiple complaint themes, so the percentages do not add up to 100%.

Fisher exact tests were used to compare the frequency of complaint themes.

The first three themes showed statistically significant differences using the notebook's adjusted significance threshold of 0.005.

Additionally, 18.0% of long-time negative reviews contained language associated with liking or loving the game, compared with 7.5% of shorter-playtime negative reviews.

### Interpretation

Long-time negative reviewers appear more likely to mention changes to the game, updates, developer decisions, and monetization.

This suggests that some players may have previously enjoyed a game but became dissatisfied over time.

However, keyword-based analysis cannot establish individual motivations or determine whether specific events caused dissatisfaction.

---

## Machine Learning

### Objective

The machine learning portion of our project investigates whether player recommendations can be predicted using gameplay hours and game characteristics.

Rather than focusing exclusively on maximizing prediction accuracy, our goal is to understand how much predictive information playtime provides and whether game context improves predictions.

### Prediction Problem

This is a **supervised binary classification problem**.

The target variable is `recommendation`, derived from Steam's original `voted_up` field.

| Target Value | Meaning |
|---|---|
| 0 | Not recommended |
| 1 | Recommended |

The model learns from existing reviews and predicts whether previously unseen reviews are positive or negative.

### Input Features

| Feature | Description |
|---|---|
| `log_playtime` | Log-transformed gameplay hours at the time of review |
| `primary_genre` | Primary genre derived from SteamSpy tags |
| `multiplayer` | Whether the game supports multiplayer |
| `story_rich` | Whether the game has a story-rich tag |
| `is_free` | Whether the game is free-to-play |

Playtime was log-transformed because the distribution contains many short sessions and a smaller number of extremely high-playtime observations.

Review text and the actual recommendation were not included as input features.

### Models

Four model configurations were evaluated.

| Model | Input Features | Purpose |
|---|---|---|
| Always Positive Baseline | None | Establish a simple benchmark |
| Playtime-only Logistic Regression | Playtime | Measure the predictive value of playtime alone |
| Context Logistic Regression | Playtime and game characteristics | Determine whether game context improves predictions |
| Context Random Forest | Playtime and game characteristics | Capture more complex and nonlinear relationships |

The Random Forest model uses 100 decision trees.

The always-positive baseline is important because approximately 78.4% of our reviews are positive. A model could achieve relatively high accuracy simply by predicting that every review is positive.

Class weighting was used in the trained models to account for this imbalance.

---

### Model Evaluation Strategy

We used two different five-fold cross-validation strategies.

#### Experiment A — Seen Games

Stratified cross-validation splits individual reviews into training and testing sets.

Different reviews from the same games can appear in both sets.

This evaluates how well the models predict new reviews of familiar games.

#### Experiment B — Unseen Games

Group-based cross-validation separates reviews by Steam App ID.

All reviews of a particular game remain together within either the training set or the testing set for each fold.

This prevents a model from learning from reviews of a game and then being evaluated on reviews of that same game.

This evaluates whether learned patterns generalize to entirely unfamiliar games.

```mermaid
flowchart TD
    A[6,998 Cleaned Reviews] --> B[Stratified 5-Fold CV]
    A --> C[Game-Grouped 5-Fold CV]
    B --> D[Train on Reviews of Familiar Games]
    C --> E[Train on a Subset of Games]
    D --> F[Test on Different Reviews]
    E --> G[Test on Entirely Unseen Games]
    F --> H[Evaluate Model Performance]
    G --> H
    H --> I[Compare Predictive Value]
```

All preprocessing transformations are fitted on training data within each fold to reduce data leakage.

---

### Evaluation Metrics

| Metric | Description |
|---|---|
| Accuracy | Percentage of correct predictions |
| Balanced Accuracy | Average recall across positive and negative classes |
| Negative Recall | Percentage of actual negative recommendations correctly identified |
| ROC-AUC | Ability to distinguish positive and negative recommendations |
| AUC Standard Deviation | Variation in ROC-AUC across evaluation folds |

ROC-AUC is particularly useful for comparing the models because our dataset contains significantly more positive reviews than negative reviews.

An ROC-AUC of 0.50 represents chance-level ranking, while 1.00 represents perfect separation.

ROC-AUC should not be confused with classification accuracy.

---

### Machine Learning Results

![Machine Learning Model Comparison](figures/ml_auc_comparison.png)

#### Mean ROC-AUC Across Five Folds

| Model | Seen Games | Unseen Games |
|---|---:|---:|
| Always Positive Baseline | 0.500 | 0.500 |
| Playtime-only Logistic Regression | 0.632 | **0.605** |
| Context Logistic Regression | 0.710 | 0.588 |
| Context Random Forest | **0.730** | 0.573 |

#### Balanced Accuracy

| Model | Seen Games | Unseen Games |
|---|---:|---:|
| Always Positive Baseline | 50.0% | 50.0% |
| Playtime-only Logistic Regression | 59.8% | **57.9%** |
| Context Logistic Regression | 65.8% | 53.4% |
| Context Random Forest | **65.9%** | 53.7% |

### Interpretation

The Random Forest model achieved the highest ROC-AUC of 0.730 when predicting reviews from familiar games.

Adding game characteristics also improved Logistic Regression performance from 0.632 to 0.710 on familiar games.

However, when evaluated on entirely unseen games, the additional game characteristics did not improve predictive performance.

The simplest playtime-only Logistic Regression model achieved the highest unseen-game ROC-AUC of 0.605.

This suggests that the contextual models may learn patterns specific to the games in our dataset rather than patterns that consistently generalize across different games.

The limited sample of 28 games and variation across evaluation folds prevent us from concluding that the simpler model will always perform better.

Nevertheless, the results demonstrate the limitations of using gameplay behavior and a small set of game characteristics to predict player satisfaction.

---

### Confusion Matrix

![Confusion Matrix for Unseen Games](figures/ml_confusion_matrix_unseen_games.png)

The confusion matrix displays the combined held-out predictions of the playtime-only Logistic Regression model when evaluated on unseen games.

| | Predicted Negative (0) | Predicted Positive (1) |
|---|---:|---:|
| Actual Negative (0) | 1,028 | 487 |
| Actual Positive (1) | 2,595 | 2,888 |

The model correctly identified 1,028 of the 1,515 actual negative reviews.

This represents approximately 67.9% negative recall across the combined held-out predictions.

However, it also incorrectly classified a considerable number of positive reviews as negative.

The model's overall accuracy was approximately 56%.

Although the always-positive baseline achieves higher overall accuracy, it fails to identify any negative reviews.

Our class-weighted model attempts to identify both recommendation classes rather than simply predicting the majority class.

The results indicate that playtime contains some predictive information, but is not sufficient for reliable individual recommendation prediction.

---

### Machine Learning Takeaways

- Playtime alone provides some predictive information.
- Adding game characteristics improves predictions for familiar games.
- The Random Forest model performs best on familiar games.
- Playtime-only Logistic Regression performs best on unseen games in our experiment.
- More complex models do not necessarily generalize better.
- Engagement alone is insufficient to reliably predict player satisfaction.

### ML Files

- [Machine Learning Notebook](notebooks/04_machine_learning.ipynb)
- [Complete Model Evaluation Results](figures/ml_model_results.csv)
- [Model Comparison Visualization](figures/ml_auc_comparison.png)
- [Confusion Matrix](figures/ml_confusion_matrix_unseen_games.png)

---

## Conclusion

Our research demonstrates that player engagement and player satisfaction are related, but they are not necessarily the same thing.

Positive recommendation rates generally increase with playtime. However, the relationship levels off after approximately 10 hours, suggesting that additional gameplay does not continuously correspond to higher satisfaction.

We also identified 133 negative reviews from players with 100 or more hours of gameplay.

Long-time negative reviewers were more likely to mention updates, changes to games, developer decisions, and monetization compared with shorter-playing negative reviewers.

Statistical analysis confirmed an association between playtime and recommendation status, while machine learning demonstrated that this relationship has limited predictive power.

Although game characteristics improved predictions for familiar games, those improvements did not reliably generalize to unseen games.

Our findings encourage gaming platforms, consumers, developers, and researchers to consider player feedback and game-specific context alongside engagement rather than treating playtime as a standalone measure of satisfaction.

Ultimately:

> Playing more does not necessarily mean enjoying more.

---

## Research Limitations

While our findings provide useful insights, several limitations should be considered.

- **Limited game sample:** Individual reviews were collected from only 28 games.
- **Sampling bias:** The dataset focuses on recent English-language Steam reviews rather than a random sample of all players.
- **Uneven review availability:** Some games contained fewer than the targeted 300 reviews.
- **Class imbalance:** Approximately 78% of reviews are positive.
- **Genre representation:** Some genres contain only a small number of sampled games.
- **Game-level clustering:** Reviews from the same game may share characteristics and are not necessarily independent.
- **Recommendation as a proxy:** Positive and negative recommendations do not directly measure emotional enjoyment.
- **Text analysis limitations:** Keyword-based complaint classification may miss context, sarcasm, and alternative explanations.
- **Model generalization:** ML performance on unseen games remains limited.
- **Correlation versus causation:** Our findings establish associations rather than causal relationships.

Future work could expand the number of games, include additional player characteristics, improve text classification, and investigate how changes to games affect player satisfaction over time.

---

## Project Structure

```text
successOnSteam/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── collect_steamspy.py
│   ├── collect_games_data.py
│   ├── collect_reviews.py
│   ├── select_games.py
│   └── collect_individual_reviews.py
│
├── data/
│   ├── raw/
│   │   ├── game_ids.csv
│   │   ├── selected_game_ids.csv
│   │   ├── games_data.csv
│   │   ├── steamspy_raw.json
│   │   ├── steamspy_page_*.json
│   │   ├── steam_reviews_summary.csv
│   │   ├── individual_reviews.csv
│   │   └── reviews/
│   │
│   ├── individual_reviews_cleaned.csv
│   │
│   └── cleaned/
│       ├── games_data.csv
│       ├── steamspy.json
│       ├── steam_reviews_summary.csv
│       └── reviews_with_games.csv
│
├── notebooks/
│   ├── raw_data.ipynb
│   ├── 01_game_cleaning.ipynb
│   ├── 02_review_cleaning.ipynb
│   ├── 03_eda_statistics.ipynb
│   └── 04_machine_learning.ipynb
│
├── figures/
│   ├── playtime_distribution_0_100.png
│   ├── review_counts_by_playtime.png
│   ├── recommendation_rate_by_playtime.png
│   ├── recommendations_by_game_context.png
│   ├── long_time_complaint_themes.png
│   ├── ml_auc_comparison.png
│   ├── ml_confusion_matrix_unseen_games.png
│   └── ml_model_results.csv
│
├── tests/
│   ├── test_review_collector.py
│   └── test_review.py
│
└── docs/
    └── Beyond_Playtime_Report_final.pdf
```

**Note:** `reviews_with_games.csv` is generated by running the combined EDA notebook. The cleaned `steamspy.json` file contains CSV-formatted data despite its extension.

### Folder Descriptions

| Folder | Purpose |
|---|---|
| `src/` | API collection and data acquisition scripts |
| `data/raw/` | Original collected datasets |
| `data/cleaned/` | Processed game data and merged datasets |
| `notebooks/` | Data cleaning, exploratory analysis, statistics, and machine learning |
| `figures/` | Research visualizations and model results |
| `tests/` | Data collection tests and validation |
| `docs/` | Research documentation and reports |

---

## Technologies and Libraries

### Programming Language

- Python

### Data Collection

- Requests
- JSON
- CSV

### Data Processing

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

### Statistical Analysis

- SciPy

### Machine Learning

- Scikit-learn
- Logistic Regression
- Random Forest
- Stratified K-Fold Cross-Validation
- Group K-Fold Cross-Validation

### Text Analysis

- Python Regular Expressions
- Keyword-based Theme Classification

### Development Tools

- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/NexaArmaan/successOnSteam.git
cd successOnSteam
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Open the Analysis Notebooks

```bash
jupyter notebook
```

The collected and cleaned datasets are already included in the repository.

Recollecting data is not necessary to explore the existing results.

### Recommended Notebook Order

| Notebook | Description |
|---|---|
| [01_game_cleaning.ipynb](notebooks/01_game_cleaning.ipynb) | Cleaning game-level data |
| [02_review_cleaning.ipynb](notebooks/02_review_cleaning.ipynb) | Cleaning individual reviews and preliminary analysis |
| [03_eda_statistics.ipynb](notebooks/03_eda_statistics.ipynb) | Combined EDA, statistical testing, and review text analysis |
| [04_machine_learning.ipynb](notebooks/04_machine_learning.ipynb) | Training, evaluating, and comparing ML models |

The notebooks can also be opened directly in VS Code using the Jupyter extension.

Select the Python interpreter associated with the project's virtual environment.

Some original cleaning notebook paths may require adjustment for local execution if they reference Google Colab.

### Optional: Recollect Individual Reviews

Select games:

```bash
python src/select_games.py --per-tier 10 --min-reviews 300
```

Test the collector using a small sample:

```bash
python src/collect_individual_reviews.py --limit-games 2 --reviews-per-game 10
```

Collect up to 300 reviews per selected game:

```bash
python src/collect_individual_reviews.py --reviews-per-game 300
```

The results are saved in:

```text
data/raw/individual_reviews.csv
```

Recollecting reviews at a different time may produce different results because Steam reviews continuously change.

Preserve the original data if reproducing the November 2026 analysis.

### Run Collector Tests

```bash
python -m unittest discover -s tests -p "test_review_collector.py" -v
```

---

## Team Responsibilities

| Member | Primary Responsibilities |
|---|---|
| Armaan Arora | API collection, individual review dataset, repository setup, machine learning, and project integration |
| Shil Patel | Combined dataset, EDA, statistical testing, long-time negative review analysis, and research report |
| D'Angelo Prepetit | Individual review cleaning, preliminary review analysis, and visualizations |
| Timothy Bas | Game data cleaning, Steam Store and SteamSpy preprocessing, and game-level statistics |

Research interpretation, documentation, presentation preparation, and final project integration were collaborative responsibilities.

---

## References and Documentation

### Data Sources and Documentation

- [SteamSpy API](https://steamspy.com/api.php)
- [Steam Store API](https://store.steampowered.com/api/appdetails)
- [Steamworks User Reviews API Documentation](https://partner.steamgames.com/doc/webapi/IUserReviewsService)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [SciPy Statistical Functions](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

### Research Documentation

- [Research Report and Literature References](docs/Beyond_Playtime_Report_final.pdf)

The statistical analysis and model evaluation notebooks provide the numerical results used in this README.

---

## Academic Purpose

This project was developed for **CSC 366 – Principles of Data Science at Farmingdale State College**, Fall 2026.

Data was collected from publicly available Steam and SteamSpy APIs for educational research and analysis.

This project is not affiliated with Valve Corporation or Steam.

---

## AI Usage

AI assistance, including Anthropic's Claude and OpenAI's ChatGPT, was used during the project for code assistance, machine learning implementation, and documentation.

The analysis is based on the collected Steam datasets and the accompanying Jupyter notebooks.

---

<p align="center">
  <strong>Beyond Playtime</strong><br>
  Understanding the difference between player engagement and player satisfaction.<br><br>
  Farmingdale State College | CSC 366 | Fall 2026
</p>

import pandas as pd

reviews = pd.read_csv("C:\\Users\\armaa\\OneDrive\\Desktop\\CSC 366 PRoject\\successOnSteam\\data\\raw\\individual_reviews.csv")

print("Total reviews:", len(reviews))
print("Total games:", reviews["appid"].nunique())

print("\nFirst five rows:")
print(reviews.head())

print("\nMissing values:")
print(reviews.isnull().sum())

print("\nPositive and negative reviews:")
print(reviews["voted_up"].value_counts())

print("\nDuplicate reviews:")
print(reviews.duplicated(
    subset=["appid", "recommendationid"]
).sum())



# Convert minutes to hours for inspection only
reviews["hours"] = reviews["playtime_at_review_min"] / 60

# Players with 100+ hours who left negative reviews
negative_100 = reviews[
    (reviews["hours"] >= 100) &
    (reviews["voted_up"] == False)
]

print("Negative reviews with 100+ hours:", len(negative_100))

# Players with 500+ hours who left negative reviews
negative_500 = reviews[
    (reviews["hours"] >= 500) &
    (reviews["voted_up"] == False)
]

print("Negative reviews with 500+ hours:", len(negative_500))

# Review counts for each game
print("\nReviews per game:")
print(reviews.groupby("appid").size().sort_values())



# All reviews from players with 100+ hours
long_time = reviews[reviews["hours"] >= 100]

print("Total 100+ hour reviews:", len(long_time))

print("\nPositive vs negative (100+ hours):")
print(long_time["voted_up"].value_counts())

# Percentage of negative reviews among long-time players
negative_rate = (
    (long_time["voted_up"] == False).mean() * 100
)

print("Negative percentage:", round(negative_rate, 2))

# Which games contributed the long-time negative reviews?
negative_100 = reviews[
    (reviews["hours"] >= 100) &
    (reviews["voted_up"] == False)
]

print("\n100+ hour negative reviews per game:")
print(negative_100.groupby("appid").size().sort_values(ascending=False))

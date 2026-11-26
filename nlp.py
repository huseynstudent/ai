import pandas as pd

CSV_FILE = "amazon_rt_yelp.csv"


def categorize(text: str):
    text = str(text).lower()

    positive_words = [
        "good", "great", "excellent", "amazing", "awesome", "love", "loved",
        "best", "delicious", "fantastic", "perfect", "friendly", "tasty", "nice",
        "yaxşı", "gözəl", "əla", "möhtəşəm", "sevimli", "dadlı"
    ]
    negative_words = [
        "bad", "worst", "awful", "terrible", "poor", "hate", "disappointed",
        "disgusting", "slow", "rude", "expensive", "cold", "dirty", "horrible",
        "pis", "kəskin", "dəhşətli", "ucuz", "yavaş"
    ]

    positive_count = sum(word in text for word in positive_words)
    negative_count = sum(word in text for word in negative_words)

    if positive_count > negative_count:
        sentiment = "müsbət"
    elif negative_count > positive_count:
        sentiment = "mənfi"
    else:
        sentiment = "neytral"

    categories = []
    category_keywords = {
        "xidmət": ["service", "staff", "waiter", "server", "friendly", "rude", "hostess"],
        "yemək/məhsul": ["food", "burger", "pizza", "sushi", "chicken", "dish", "taste", "meal", "breakfast", "product"],
        "çatdırılma": ["delivery", "shipping", "order", "arrived", "package"],
        "qiymət": ["price", "expensive", "cheap", "priced", "cost", "value"],
        "atmosfer": ["place", "atmosphere", "ambiance", "clean", "dirty", "patio", "music"]
    }

    for category, keywords in category_keywords.items():
        if any(keyword in text for keyword in keywords):
            categories.append(category)

    return sentiment, ", ".join(categories) if categories else "digər"


def main():
    df = pd.read_csv(CSV_FILE)

    if "text" not in df.columns:
        raise ValueError("CSV-də 'text' adlı sütun tapılmadı")

    df[["sentiment", "category"]] = df["text"].apply(
        lambda text: pd.Series(categorize(text))
    )

    print(df[["text", "source", "sentiment", "category"]].head())
    df.to_csv("categorized_reviews.csv", index=False, encoding="utf-8-sig")
    print("\nNəticə categorized_reviews.csv faylına yazıldı.")


if __name__ == "__main__":
    main()

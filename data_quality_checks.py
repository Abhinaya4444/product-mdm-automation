import pandas as pd

df = pd.read_csv("data/enriched_products.csv")

def check_row(row):
    score = 100
    if row["price"] <= 0:
        score -= 30
    if pd.isna(row["Color"]):
        score -= 10
    if pd.isna(row["Size"]):
        score -= 10
    if row["brand"] == "Unknown":
        score -= 10
    return score

df["Quality_Score"] = df.apply(check_row, axis=1)
df["Quality_Status"] = df["Quality_Score"].apply(lambda x: "Good" if x >= 70 else "Needs Review")

df.to_csv("data/enriched_products.csv", index=False)
df.to_excel("data/enriched_products.xlsx", index=False)

summary = {
    "Total Products": len(df),
    "Good Quality Products": len(df[df["Quality_Status"] == "Good"]),
    "Needs Review Products": len(df[df["Quality_Status"] == "Needs Review"])
}

pd.DataFrame([summary]).to_excel("data/quality_summary.xlsx", index=False)
print("Data quality checks completed")

import pandas as pd
import re

df = pd.read_csv("data/raw_products.csv")

colors = ["Blue", "Black", "Red", "Grey", "White"]
sizes = ["S", "M", "L", "XL", "XXL"]
materials = ["cotton", "silk", "leather", "polyester"]

def extract_attribute(text, values):
    if pd.isna(text):
        return None
    for v in values:
        if re.search(rf"\b{v}\b", text, re.IGNORECASE):
            return v
    return None

df["Color"] = df["description"].apply(lambda x: extract_attribute(x, colors))
df["Size"] = df["description"].apply(lambda x: extract_attribute(x, sizes))
df["Material"] = df["description"].apply(lambda x: extract_attribute(x, materials))

df["brand"] = df["brand"].fillna("Unknown")
df["category"] = df["category"].str.title()

df.to_csv("data/enriched_products.csv", index=False)
print("Attribute extraction completed")

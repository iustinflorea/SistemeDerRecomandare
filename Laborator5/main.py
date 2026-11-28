
import json
import csv
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. dataset
with open("tesco_sample.json", "r", encoding="utf-8") as file:
    products = json.load(file)

print(f"Number of products: {len(products)}")


# 2. curata HTML
def clean_html(html_text):
    if not html_text:
        return ""

    soup = BeautifulSoup(html_text, "html.parser")
    return soup.get_text(separator=" ", strip=True)


# 3. extragere nume si descriere
product_names = []
descriptions = []
seen_descriptions = set()

for product in products:
    name = product.get("name", "")
    description = clean_html(product.get("description", ""))

    if len(description.split()) >= 10:

        # ignora duplicatele
        if description not in seen_descriptions:
            product_names.append(name)
            descriptions.append(description)
            seen_descriptions.add(description)

print(f"Products with unique descriptions: {len(descriptions)}")


# 4. TF-IDF 
vectorizer = TfidfVectorizer(
    stop_words="english",
    min_df=2
)
tfidf_matrix = vectorizer.fit_transform(descriptions)

print("\nTF-IDF Vectorization:")
print("Matrix shape:", tfidf_matrix.shape)
print("Number of unique words:",
      len(vectorizer.get_feature_names_out()))


# 5. Cosine Similarity
similarity_matrix = cosine_similarity(tfidf_matrix)

similar_pairs = []

for i in range(len(product_names)):
    for j in range(i + 1, len(product_names)):
        similar_pairs.append(
            (similarity_matrix[i][j], product_names[i], product_names[j])
        )

similar_pairs.sort(reverse=True)

print("\nTop 5 most similar product pairs:")

for score, product1, product2 in similar_pairs[:5]:
    print(f"{product1} <-> {product2}: {score:.4f}")

print("\nCosine Similarity Matrix:")
print("Matrix shape:", similarity_matrix.shape)


# 6.  CSV
with open("similarity_matrix.csv", "w", newline="",
          encoding="utf-8-sig") as file:

    writer = csv.writer(file)
    writer.writerow(["Product"] + product_names)

    for i, row in enumerate(similarity_matrix):
        writer.writerow([product_names[i]] + row.tolist())

print("\nSimilarity matrix saved to similarity_matrix.csv")


# 7. cele mai similare produse
max_similarity = -1
best_pair = (0, 1)

for i in range(len(product_names)):
    for j in range(i + 1, len(product_names)):
        if product_names[i] == product_names[j]:
            continue

        if similarity_matrix[i][j] > max_similarity:
            max_similarity = similarity_matrix[i][j]
            best_pair = (i, j)

# 8. rezultate
i, j = best_pair

print("\nMost similar different products:")
print("Product 1:", product_names[i])
print("Product 2:", product_names[j])
print("Cosine Similarity Score:", round(max_similarity, 4))

print("\n--- DESCRIPTION CHECK ---")

print("\nProduct 1:", product_names[i])
print(descriptions[i][:1000])

print("\nProduct 2:", product_names[j])
print(descriptions[j][:1000])

print("\nAre descriptions identical?", descriptions[i] == descriptions[j])
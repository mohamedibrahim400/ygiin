from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-base")

sentences = [
    "ما حكم التدخين؟",
    "هل التدخين حرام؟",
    "كيف أتوب من الذنوب؟"
]

embeddings = model.encode(sentences, normalize_embeddings=True)
print("Embeddings shape:", embeddings.shape)

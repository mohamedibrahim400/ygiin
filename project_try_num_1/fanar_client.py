import requests

FANAR_RERANK_URL = "https://your-fanar-api-url.com/rerank"  
FANAR_CHAT_URL = "https://api.fanar.qa/v1/chat/completions"  
FANAR_API_KEY = "tAboHqlkKtEBQQpyM44HNP30nE4gTgXd"


def rerank_with_fanar(query, snippets):
    payload = {
        "query": query,
        "documents": snippets
    }
    headers = {
        "Authorization": f"Bearer {FANAR_API_KEY}",
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(FANAR_RERANK_URL, json=payload, headers=headers)
        response.raise_for_status()
        return response.json().get("reranked_indexes", [])
    except Exception as e:
        print(f"[Fanar Rerank Error] {e}")
        return []


def get_multiple_answers_from_fanar(question, count=3):
    url = "https://api.fanar.qa/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {FANAR_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "Islamic-RAG",  # ✅ Correct model name
        "messages": [
            {"role": "system", "content": "أجب على الأسئلة الإسلامية بإجابات دقيقة وواضحة"},
            {"role": "user", "content": question}
        ],
        "max_tokens": 500,
        "temperature": 0.7,
        "n": count
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        choices = data.get("choices", [])
        answers = [c["message"]["content"] for c in choices if "message" in c]
        return [
            {"question": question, "answer": ans, "source": "Fanar AI"}
            for ans in answers
        ]
    except Exception as e:
        print(f"Fanar Multiple Answer Error: {e}")
        print(response.text if 'response' in locals() else '')
        return []

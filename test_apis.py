import os
import sys
from dotenv import load_dotenv

if sys.platform.startswith('win'):
    import sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

load_dotenv()

# Gemini Embeddings
gemini_key = os.getenv("GEMINI_API_KEY")
if gemini_key:
    for model_name in ["models/embedding-001", "embedding-001"]:
        try:
            from langchain_google_genai import GoogleGenerativeAIEmbeddings
            embeddings = GoogleGenerativeAIEmbeddings(model=model_name)
            res = embeddings.embed_query("Hello world")
            print(f"[OK] Google Gemini ({model_name}): SUCCESS")
            break
        except Exception as e:
            print(f"[ERROR] Google Gemini ({model_name}) failed: {e}")
else:
    print("[ERROR] Google Gemini: Key missing")

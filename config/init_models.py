from transformers import CLIPProcessor, CLIPModel
from google import genai
from pinecone.grpc import PineconeGRPC as Pinecone
from pinecone import ServerlessSpec
from .config import GEMINI_API_KEY, PINECONE_API_KEY, PINECONE_ENV, INDEX_NAME, DIMENSION, device

# CLIP setup
clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(device)
clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

# Gemini setup
gemini_client = genai.Client(api_key=GEMINI_API_KEY)

# Pinecone setup
pc = Pinecone(api_key=PINECONE_API_KEY)

existing_indexes = [idx["name"] for idx in pc.list_indexes()]
if INDEX_NAME not in existing_indexes:
    print(f"Creating Pinecone index '{INDEX_NAME}'...")
    pc.create_index(
        name=INDEX_NAME,
        dimension=DIMENSION,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1")
    )
else:
    print(f"Pinecone index '{INDEX_NAME}' already exists.")

print("✅ Pinecone connected successfully.")

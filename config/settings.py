
from dotenv import load_dotenv
from langchain_core.rate_limiters import InMemoryRateLimiter
import os

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

load_dotenv()

# (Optional but recommended) Fail fast if key is missing
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError(
        "GOOGLE_API_KEY not found. "
        "Set it in .env or environment variables."
    )

# Define a rate limiter for 5 requests per minute (0.083 requests per second)
rate_limiter = InMemoryRateLimiter(
    requests_per_second=0.083,
    check_every_n_seconds=0.1,
    max_bucket_size=1 # Prevents any "bursts"
)

LLM = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    rate_limiter=rate_limiter,
    temperature=0.2
)

EMBEDDINGS = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004"
)

# Research control parameters
CONFIDENCE_THRESHOLD = 0.75
MAX_ITERATIONS = 3


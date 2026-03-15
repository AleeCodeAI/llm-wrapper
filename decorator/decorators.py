from functools import wraps
import logging

# Configure logging to show green messages in terminal
logging.basicConfig(level=logging.INFO, format='%(message)s')
GREEN = "\033[92m"
RESET = "\033[0m"

# =============================== LLM RETRY DECORATOR ===============================

def llm_retry(max_retries=3):
    """
    Retry decorator for instance methods like LLM.generate_response().
    Retries only when an exception occurs (e.g., APIError),
    logs each attempt, and preserves the original function metadata.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:  # I can narrow to APIError if desired
                    last_exception = e
                    print(f"[Retry {attempt}/{max_retries}] Exception: {e}")
                    if attempt == max_retries:
                        print("All retries failed. Raising the original exception.")
                        raise last_exception

        return wrapper
    return decorator

# =============================== LLM LOGGING ===============================

def llm_logger(func):
    """
    Simple logging decorator for LLM functions.
    Logs before and after the function call using Python logging.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"{GREEN}[LLMRequest] Starting...{RESET}")
        result = func(*args, **kwargs)
        logging.info(f"{GREEN}[LLMRequest] Finished.{RESET}")
        return result
    return wrapper

# =============================== LLM CACHING DECORATOR ===============================

def llm_cache(func):
    """
    Caching decorator for LLM functions.
    Returns a cached response if the same model, system prompt, and user prompt are used.
    """
    _cache = {}

    @wraps(func)
    def wrapper(self, *args, **kwargs):
        key = f"{self.model}:{self.system_prompt}:{self.user_prompt}"
        if key in _cache:
            print("[LLMCache] Returning cached response")
            return _cache[key]

        result = func(self, *args, **kwargs)
        _cache[key] = result
        return result

    return wrapper
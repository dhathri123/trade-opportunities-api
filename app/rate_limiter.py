from fastapi import HTTPException
import time

REQUEST_LIMIT = 10
WINDOW = 60
sessions = {}

def rate_limit(token=Depends):
    now = time.time()
    window_start = now - WINDOW

    history = sessions.get(token, [])
    history = [t for t in history if t > window_start]

    if len(history) >= REQUEST_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    history.append(now)
    sessions[token] = history

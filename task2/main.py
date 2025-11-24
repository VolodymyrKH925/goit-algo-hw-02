from collections import deque

def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    
    dq = deque(cleaned)

    if len(dq) <= 1: return False
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False

    return True


# --- Тести ---
examples = [
    "level",
    "RaceCar",
    "A man a plan a canal Panama",
    "not a palindrome",
    "a", 
    "1234321!"
]

for e in examples:
    print(f"{e!r}: {is_palindrome(e)}")
# Ex 7 — AI-Powered Code Generation & Debugging Assistant

**Aim:** Use a code-pretrained LLM (CodeGen-350M-mono) to generate a function
from an instruction and to suggest a bug fix.

## Run
```bash
pip install -r requirements.txt
python code_assistant.py
```

## Expected Output (from lab manual)
```
Generated Function:
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

Debug Suggestion:
def factorial_fixed(n):
    result = 1
    for i in range(1, n+1):
        result = result * i
    return result
```

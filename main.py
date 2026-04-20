import random
import string

def random_username(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

print(random_username())
```

```python
import random
import string

def random_username(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

print(random_username(10))  # 10 ta belgidan iborat username
print(random_username(15))  # 15 ta belgidan iborat username

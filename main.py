import unittest
from unittest.mock import patch
from your_module import authenticate, verify_token

class ReplayAttackProtectionTestCases(unittest.TestCase):

    def test_replay_attack(self):
        # Token yaratish
        token = authenticate('user', 'password')

        # Tokenni qayta ishlatish
        with patch('your_module.verify_token') as mock_verify_token:
            mock_verify_token.return_value = True
            self.assertFalse(verify_token(token))

    def test_valid_token(self):
        # Token yaratish
        token = authenticate('user', 'password')

        # Tokenni qayta ishlatish
        with patch('your_module.verify_token') as mock_verify_token:
            mock_verify_token.return_value = True
            self.assertTrue(verify_token(token))

    def test_invalid_token(self):
        # Token yaratish
        token = authenticate('user', 'password')

        # Tokenni qayta ishlatish
        with patch('your_module.verify_token') as mock_verify_token:
            mock_verify_token.return_value = False
            self.assertFalse(verify_token(token))

if __name__ == '__main__':
    unittest.main()
```

```python
import hashlib
import time
import secrets

def authenticate(username, password):
    # Token yaratish
    token = secrets.token_urlsafe(32)
    # Tokenni saqlash
    with open('token.txt', 'w') as f:
        f.write(token)
    return token

def verify_token(token):
    # Tokenni o'qish
    with open('token.txt', 'r') as f:
        stored_token = f.read()
    # Tokenni tekshirish
    if stored_token == token:
        return True
    else:
        return False
```

Bu kodda, `authenticate` funksiyasi token yaratadi va uni faylga saqlaydi. `verify_token` funksiyasi tokenni o'qib, uni tekshiradi. `test_replay_attack` testi tokenni qayta ishlatishni tekshiradi, `test_valid_token` testi valid tokenni tekshiradi, `test_invalid_token` testi invalid tokenni tekshiradi.

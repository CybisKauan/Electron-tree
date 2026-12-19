
"""
Gerenciamento de limites de requisições do OpenRouter.

Registra modelos limitados e controla o período
de espera antes de permitir novas tentativas.
"""

import time

from .config import RATE_LIMIT_COOLDOWN


class RateLimitManager:
    """Controla o cooldown individual de cada modelo."""

    def __init__(self) -> None:
        self._rate_limited: dict[str, float] = {}

    def is_rate_limited(self, model: str) -> bool:
        """Verifica se um modelo ainda está em cooldown."""
        timestamp = self._rate_limited.get(model)

        if timestamp is None:
            return False

        if time.time() - timestamp > RATE_LIMIT_COOLDOWN:
            del self._rate_limited[model]
            return False

        return True

    def mark_rate_limited(self, model: str) -> None:
        """Registra um modelo que atingiu o limite."""
        self._rate_limited[model] = time.time()

    def available_models(self) -> list[str]:
        """Retorna os modelos atualmente limitados."""
        return [
            model
            for model in self._rate_limited
            if self.is_rate_limited(model)
        ]

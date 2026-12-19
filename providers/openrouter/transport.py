
"""
Transporte HTTP do provedor OpenRouter.

Responsável por enviar requisições à API,
processar respostas e executar fallback entre modelos.
"""

import logging
import time

import requests

from typing import Optional

from .config import (
    API_URL,
    DEFAULT_MAX_TOKENS,
    DEFAULT_TEMPERATURE,
    MAX_RETRIES_PER_MODEL,
    REQUEST_TIMEOUT,
    RETRY_DELAY,
)

from .rate_limit import RateLimitManager


logger = logging.getLogger("openrouter_client")


class OpenRouterTransport:
    """Gerencia a comunicação HTTP com o OpenRouter."""

    def __init__(
        self,
        headers: dict,
        rate_limit: RateLimitManager,
    ) -> None:
        self.headers = headers
        self.rate_limit = rate_limit

    def call(
        self,
        model: str,
        messages: list[dict],
        max_tokens: int = DEFAULT_MAX_TOKENS,
        temperature: float = DEFAULT_TEMPERATURE,
        response_format: Optional[dict] = None,
    ) -> Optional[str]:
        """Envia uma requisição para um modelo específico."""

        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }

        if response_format:
            payload["response_format"] = response_format

        for attempt in range(1, MAX_RETRIES_PER_MODEL + 1):
            try:
                response = requests.post(
                    API_URL,
                    headers=self.headers,
                    json=payload,
                    timeout=REQUEST_TIMEOUT,
                )

                if response.status_code == 429:
                    self.rate_limit.mark_rate_limited(model)

                    logger.warning(
                        f"[OpenRouter] Limite atingido: {model}"
                    )
                    return None

                if response.status_code == 200:
                    data = response.json()

                    content = (
                        data.get("choices", [{}])[0]
                        .get("message", {})
                        .get("content", "")
                    )

                    return content.strip() if content else None

                logger.warning(
                    f"[OpenRouter] {model} → HTTP "
                    f"{response.status_code} "
                    f"(tentativa {attempt}/{MAX_RETRIES_PER_MODEL})"
                )

            except requests.exceptions.Timeout:
                logger.warning(
                    f"[OpenRouter] {model} → Tempo esgotado "
                    f"(tentativa {attempt}/{MAX_RETRIES_PER_MODEL})"
                )

            except requests.exceptions.RequestException as error:
                logger.error(
                    f"[OpenRouter] Erro de comunicação: {error}"
                )

            except Exception as error:
                logger.error(
                    f"[OpenRouter] Erro inesperado: {error}"
                )

            if attempt < MAX_RETRIES_PER_MODEL:
                time.sleep(RETRY_DELAY)

        return None

    def call_with_fallback(
        self,
        pool: list[str],
        messages: list[dict],
        model: Optional[str] = None,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        temperature: float = DEFAULT_TEMPERATURE,
        response_format: Optional[dict] = None,
    ) -> str:
        """Tenta o modelo solicitado e depois os modelos alternativos."""

        if model and not self.rate_limit.is_rate_limited(model):
            result = self.call(
                model,
                messages,
                max_tokens,
                temperature,
                response_format,
            )

            if result:
                return result

            logger.info(
                f"[OpenRouter] Recorrendo ao grupo de modelos: {model}"
            )

        for fallback_model in pool:
            if self.rate_limit.is_rate_limited(fallback_model):
                continue

            logger.info(f"[OpenRouter] Tentando: {fallback_model}")

            result = self.call(
                fallback_model,
                messages,
                max_tokens,
                temperature,
                response_format,
            )

            if result:
                logger.info(
                    f"[OpenRouter] Sucesso: {fallback_model}"
                )
                return result

        raise RuntimeError(
            "[OpenRouter] Todos os modelos falharam ou estão "
            "com limite de taxa. Verifique sua chave e conexão."
        )

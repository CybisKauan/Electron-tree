"""
Sistema de visão computacional do Electron-tree.

Gerencia o envio de imagens para o OpenRouter,
incluindo imagens em Base64 e arquivos locais.
"""

import base64

from pathlib import Path
from typing import Optional

from .models import VISION_MODELS
from .transport import OpenRouterTransport


class OpenRouterVision:
    """Gerencia a análise de imagens pelo OpenRouter."""

    def __init__(self, transport: OpenRouterTransport) -> None:
        self.transport = transport

    def vision(
        self,
        prompt: str,
        image_b64: str,
        mime: str = "image/png",
        system: str = (
            "Analise a imagem e descreva o que você vê "
            "de forma clara e concisa."
        ),
        model: Optional[str] = None,
        max_tokens: int = 1024,
    ) -> str:
        """Analisa uma imagem fornecida em Base64."""

        messages = [
            {
                "role": "system",
                "content": system,
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime};base64,{image_b64}"
                        },
                    },
                    {
                        "type": "text",
                        "text": prompt,
                    },
                ],
            },
        ]

        return self.transport.call_with_fallback(
            VISION_MODELS,
            messages,
            model,
            max_tokens,
            temperature=0.2,
        )

    def vision_from_file(
        self,
        prompt: str,
        image_path: str,
        system: str = (
            "Analise a imagem e descreva o que você vê "
            "de forma clara e concisa."
        ),
        model: Optional[str] = None,
        max_tokens: int = 1024,
    ) -> str:
        """Carrega uma imagem local e encaminha para análise."""

        path = Path(image_path)

        mime_map = {
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".webp": "image/webp",
            ".gif": "image/gif",
        }

        mime = mime_map.get(
            path.suffix.lower(),
            "image/png",
        )

        with open(path, "rb") as file:
            image_b64 = base64.b64encode(
                file.read()
            ).decode("utf-8")

        return self.vision(
            prompt,
            image_b64,
            mime,
            system,
            model,
            max_tokens,
        )
"""
Electron-tree — Provedor OpenRouter.

Disponibiliza o cliente principal para comunicação
com modelos de linguagem e visão do OpenRouter.
"""

from .client import OpenRouterClient

__all__ = [
    "OpenRouterClient",
]

"""
Autenticação do provedor OpenRouter.

Localiza o arquivo de credenciais e carrega
a chave de acesso armazenada em JSON.
"""

import json
import sys
from pathlib import Path


def get_base_dir() -> Path:
    """Retorna o diretório principal da aplicação."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent

    return Path(__file__).resolve().parents[2]


BASE_DIR = get_base_dir()
API_KEY_PATH = BASE_DIR / "config" / "api_keys.json"


def load_api_key() -> str:
    """Carrega e valida a chave de acesso do OpenRouter."""
    try:
        with open(API_KEY_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)

        key = data.get("openrouter_api_key", "").strip()

        if not key:
            raise ValueError(
                "openrouter_api_key está vazia em api_keys.json"
            )

        return key

    except FileNotFoundError:
        raise RuntimeError(
            f"api_keys.json não encontrado em: {API_KEY_PATH}"
        )

    except Exception as error:
        raise RuntimeError(
            f"Falha ao carregar a chave do OpenRouter: {error}"
        ) from error

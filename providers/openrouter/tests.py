"""
Autotestes do provedor OpenRouter.

Verifica comunicação, respostas JSON,
histórico de conversas e disponibilidade dos modelos.
"""

import logging

from .client import OpenRouterClient


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("openrouter_tests")


def run_tests() -> None:
    """Executa os testes básicos do cliente."""

    client = OpenRouterClient()

    print("=" * 55)
    print(" Electron-tree — Autoteste OpenRouter")
    print("=" * 55)

    print("\n[TESTE 1] Chat básico...")

    try:
        reply = client.chat("Apresente-se em uma frase.")

        print(f"Resposta: {reply}")
        print("Status: APROVADO")

    except Exception as error:
        print(f"Status: FALHOU — {error}")

    print("\n[TESTE 2] Modo JSON...")

    try:
        data = client.chat_json(
            'Liste 3 linguagens de programação. '
            'Formato: {"languages": ["a", "b", "c"]}',
            system="Retorne apenas JSON válido. Sem texto extra.",
        )

        print(f"Resposta: {data}")
        print("Status: APROVADO")

    except Exception as error:
        print(f"Status: FALHOU — {error}")

    print("\n[TESTE 3] Conversa com várias trocas...")

    try:
        history = [
            {
                "role": "system",
                "content": "Você é um assistente prestativo. Seja breve.",
            },
            {
                "role": "user",
                "content": "Meu nome é Kauan Cybis.",
            },
            {
                "role": "assistant",
                "content": "Olá, como posso ajudar?",
            },
            {
                "role": "user",
                "content": "Qual é o meu nome?",
            },
        ]

        reply = client.multi_turn(history)

        print(f"Resposta: {reply}")
        print("Status: APROVADO")

    except Exception as error:
        print(f"Status: FALHOU — {error}")

    print("\n[TESTE 4] Informações dos modelos...")

    try:
        info = client.available_models()

        print(f"Modelos de texto: {info['total_text']}")
        print(f"Modelos de visão: {info['total_vision']}")
        print(f"Modelos limitados: {info['rate_limited'] or 'nenhum'}")
        print("Status: APROVADO")

    except Exception as error:
        print(f"Status: FALHOU — {error}")

    print("\n" + "=" * 55)
    print("Testes concluídos.")
    print("=" * 55)


if __name__ == "__main__":
    run_tests()
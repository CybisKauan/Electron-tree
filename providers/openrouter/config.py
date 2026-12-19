
"""
Configurações do provedor OpenRouter.

Centraliza os parâmetros utilizados nas requisições,
incluindo URL, limites, temperatura e tempo de espera.
"""

# Endpoint da API
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Parâmetros padrão de geração
DEFAULT_MAX_TOKENS = 4096
DEFAULT_TEMPERATURE = 0.7

# Configurações de comunicação
REQUEST_TIMEOUT = 60
MAX_RETRIES_PER_MODEL = 2
RETRY_DELAY = 2

# Controle de limite de requisições
RATE_LIMIT_COOLDOWN = 60

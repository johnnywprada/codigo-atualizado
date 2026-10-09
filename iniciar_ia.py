import pyautogui
import time
import pyperclip
import os

# --- PROMPTS ---
texto_montar_prova = """Atue como um formatador de documentos. Eu vou te fornecer um código HTML contendo questões de prova.

Sua tarefa é extrair o texto e organizá-lo para leitura, ignorando qualquer tag HTML.

Siga ESTE PADRÃO de formatação para cada questão:
1. [Texto do Enunciado da Pergunta]
   a) [Texto da alternativa A]
   b) [Texto da alternativa B]
   c) [Texto da alternativa C]
   d) [Texto da alternativa D]
   e) [Texto da alternativa E]

REGRAS CRÍTICAS:
- NÃO marque a resposta correta (não coloque negrito, itálico ou asteriscos na certa).
- NÃO gere gabarito no final.
- NÃO resolva as questões.
- Apenas extraia e organize o texto limpo para que eu possa copiar.

Entendido? Aguarde o HTML."""

texto_resposta_nerd = """Atue como um estudante 'Nerd Nota 10', aquele que domina totalmente o assunto e não aceita errar.

Eu vou colar abaixo uma lista de questões (texto formatado). Sua missão é analisar cada uma e identificar a resposta correta com precisão cirúrgica.

Gere a saída EXATAMENTE neste formato padrão para cada questão:
"Número. Letra) Texto da alternativa"

Exemplo:
1. b) O texto exato da alternativa correta.
2. c) O texto exato da alternativa correta.

REGRAS:
1. Traga OBRIGATORIAMENTE o texto da alternativa ao lado da letra (isso é minha garantia de que você leu certo).
2. Não dê explicações, não faça introduções e não converse. Quero apenas a lista seca e direta.
3. Se tiver dúvida, escolha a mais lógica tecnicamente, mas mantenha o formato.

Aguarde as questões."""

texto_consolidar_votos = """Atue como um auditor de respostas. Eu vou colar abaixo as respostas geradas por várias IAs diferentes para uma mesma prova, todas misturadas ou em sequência.

Sua tarefa é agrupar as respostas pelo número da questão e contar quantos votos cada alternativa recebeu.

Gere o relatório FINAL estritamente neste formato (uma linha por questão):
questão [N] teve: ([Qtd])Letra, ([Qtd])Letra

Regras de formatação:
1. Ordene dentro da linha da alternativa mais votada para a menos votada.
2. Use parênteses para a quantidade e a letra logo em seguida.

Exemplo de como deve ficar a saída:
questão 1 teve: (3)a, (1)b
questão 2 teve: (4)c
questão 3 teve: (2)a, (2)d

Apenas o relatório, sem conversas. Aguarde eu colar as respostas."""

# --- CONFIGURAÇÃO DOS BOTS E ABAS ---
# Ordem exata: 1 a 5 (Nerds), 6 (Formatador), 7 (Auditor)
config_abas = [
    {"nome": "Gemini (Nerd)",    "url": "https://gemini.google.com/app", "coord": (621, 368), "prompt": texto_resposta_nerd},
    {"nome": "ChatGPT (Nerd)",   "url": "https://chatgpt.com/",          "coord": (596, 368), "prompt": texto_resposta_nerd},
    {"nome": "Copilot (Nerd)",   "url": "https://copilot.microsoft.com/","coord": (430, 367), "prompt": texto_resposta_nerd},
    {"nome": "DeepSeek (Nerd)",  "url": "https://chat.deepseek.com/",    "coord": (530, 412), "prompt": texto_resposta_nerd},
    {"nome": "Qwen (Nerd)",      "url": "https://chat.qwen.ai/",         "coord": (596, 365), "prompt": texto_resposta_nerd},
    {"nome": "DeepSeek (Prova)", "url": "https://chat.deepseek.com/",    "coord": (530, 412), "prompt": texto_montar_prova},
    {"nome": "DeepSeek (Votos)", "url": "https://chat.deepseek.com/",    "coord": (530, 412), "prompt": texto_consolidar_votos}
]

# --- EXECUÇÃO ---

# 1. Abre o Edge com TODAS as abas simultaneamente via terminal do Windows
print("Iniciando Edge e carregando todas as abas...")
urls_string = " ".join([aba["url"] for aba in config_abas])
os.system(f'start msedge {urls_string}')

# Aguarda o carregamento pesado de todas as páginas
time.sleep(10) 

# 2. Loop de injeção dos prompts
for i, aba in enumerate(config_abas):
    numero_aba = str(i + 1)
    
    # Navega para a aba
    pyautogui.hotkey("ctrl", numero_aba)
    time.sleep(0.5)
    
    # Copia o prompt específico desta aba para a área de transferência
    pyperclip.copy(aba["prompt"])
    
    # Clica no chat, cola e envia
    pyautogui.click(aba["coord"])
    time.sleep(0.5) # Pausa leve para garantir o foco no campo
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)   # Pausa para o navegador renderizar o texto colado
    pyautogui.press("enter")
    
    print(f"[{aba['nome']}] Preparado na Aba {numero_aba}.")

# Retorna para a primeira aba ou foca no VSCode
time.sleep(1)
# pyautogui.click((377, 755)) # Foco no VSCode se necessário
print("\nTodas as IAs foram inicializadas com sucesso.")
import pyautogui
import time
import keyboard

# Configurações globais
pyautogui.PAUSE = 0.5
PAUSA_TELA = 1
PAUSE_IMAGE = 4
PAUSE_COPY = 2

# Estruturação de dados
bots_ia = [
    {'nome': 'Gemini', 'aba': '1', 'chat': (447, 633), 'enter': (1006, 631), 'fim': (277, 304), 'copy': (457, 566)},
    {'nome': 'ChatGPT', 'aba': '2', 'chat': (425, 654), 'enter': (1064, 659), 'fim': (258, 352), 'copy': (332, 539)},
    {'nome': 'Copilot', 'aba': '3', 'chat': (399, 597), 'enter': (1042, 646), 'fim': (271, 362), 'copy': (469, 521)},
    {'nome': 'DeepSeek', 'aba': '4', 'chat': (424, 610), 'enter': (1007, 664), 'fim': (235, 323), 'copy': (352, 534)},
    {'nome': 'Qwen', 'aba': '5', 'chat': (419, 651), 'enter': (1087, 645), 'fim': (202, 274), 'copy': (324, 502)}
]

aba_compilador = "7" 
chat_compilador = (447, 600) 

def aguardar_confirmacao(mensagem):
    """Pausa a execução até o operador pressionar F8."""
    print(f"\n{mensagem}")
    print(">> Pressione [F8] para avançar...")
    keyboard.wait("f8")
    time.sleep(0.3) # Debounce de segurança

# --- FASE 1: ENVIO ---
print("="*40)
print("INICIANDO FASE 1: ENVIO DOS PROMPTS")
print("="*40)
pyautogui.click((326, 749)) # Foco no navegador Edge

for bot in bots_ia:
    pyautogui.hotkey("ctrl", bot["aba"])
    time.sleep(PAUSA_TELA)
    pyautogui.click(bot["chat"])
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSE_IMAGE)
    pyautogui.click(bot["enter"])
    
    aguardar_confirmacao(f"[{bot['nome']}] Prompt colado e enviado. Ir para a próxima IA?")

# --- TRANSIÇÃO ---
print("\n" + "="*40)
print("AGUARDANDO PROCESSAMENTO")
print("="*40)
aguardar_confirmacao("Todas as perguntas foram enviadas. Verifique as abas. Pressione [F8] APENAS QUANDO TODAS as respostas estiverem prontas.")

# Garante que o navegador esteja em foco antes de iniciar a coleta
# pyautogui.click((326, 749)) 
time.sleep(0.5)

# --- FASE 2: COLETA ---
print("\n" + "="*40)
print("INICIANDO FASE 2: COLETA E COMPILAÇÃO")
print("="*40)

for bot in bots_ia:
    pyautogui.hotkey("ctrl", bot["aba"])
    time.sleep(PAUSA_TELA) 
    
    pyautogui.click(bot["fim"])
    pyautogui.press("end")
    pyautogui.click(bot["copy"])
    
    aguardar_confirmacao(f"[{bot['nome']}] Texto copiado. Ir para aba de compilação e colar?")
    
    # Transição e colagem
    pyautogui.hotkey("ctrl", aba_compilador)
    time.sleep(PAUSA_TELA)
    # pyautogui.click(chat_compilador) 
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("shift", "enter")
    pyautogui.write(f"Resposta do {bot['nome']} É:")
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("ctrl", "v")
    
    aguardar_confirmacao(f"[{bot['nome']}] Resposta colada no compilador. Avançar para a próxima coleta?")

# --- FINALIZAÇÃO ---
time.sleep(0.5)
pyautogui.press("enter")
print("\nProcesso concluído com sucesso.")
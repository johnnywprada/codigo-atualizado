import pyautogui
import time

# Configurações globais
pyautogui.PAUSE = 0.5
PAUSA_TELA = 1
PAUSE_IMAGE = 4
TEMPO_GERACAO = 15
CARREGA_RESPOSTA = 10
PAUSE_COPY = 3.5

# Estruturação de dados: centraliza a configuração e facilita a adição de novas IAs
bots_ia = [
    {'nome': 'Gemini', 'aba': '1', 'chat': (447, 633), 'enter': (1006, 631), 'fim': (277, 304), 'copy': (457, 566)},
    {'nome': 'ChatGPT', 'aba': '2', 'chat': (425, 654), 'enter': (1064, 659), 'fim': (258, 352), 'copy': (332, 539)},
    {'nome': 'Copilot', 'aba': '3', 'chat': (399, 597), 'enter': (1042, 646), 'fim': (271, 362), 'copy': (469, 521)},
    {'nome': 'DeepSeek', 'aba': '4', 'chat': (424, 610), 'enter': (1007, 664), 'fim': (235, 323), 'copy': (352, 534)},
    {'nome': 'Qwen', 'aba': '5', 'chat': (419, 651), 'enter': (1087, 645), 'fim': (202, 274), 'copy': (324, 502)}
]

aba_compilador = "7" # Aba onde as respostas serão coladas
chat_compilador = (447, 600) # Assumindo a coordenada de input do compilador (ajuste se necessário)

# 1. Fase de Envio: Iterar sobre a lista para enviar os prompts
pyautogui.click((326, 749)) # Foco no navegador Edge

for bot in bots_ia:
    pyautogui.hotkey("ctrl", bot["aba"])
    time.sleep(PAUSA_TELA)
    pyautogui.click(bot["chat"])
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSE_IMAGE)
    pyautogui.click(bot["enter"])

# Aguardar o processamento das respostas
time.sleep(TEMPO_GERACAO)

# 2. Fase de Coleta: Iterar para copiar e colar no destino final
for bot in bots_ia:
    pyautogui.hotkey("ctrl", bot["aba"])
    time.sleep(CARREGA_RESPOSTA)
    pyautogui.click(bot["fim"])
    pyautogui.press("end")
    pyautogui.click(bot["copy"])
    time.sleep(PAUSE_COPY)
    
    # Colar na aba de compilação
    pyautogui.hotkey("ctrl", aba_compilador)
    pyautogui.click(chat_compilador) 
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("shift", "enter")
    pyautogui.write(f"Resposta do {bot['nome']} É:")
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("ctrl", "v")
    

# Envio final na aba de compilação
time.sleep(2.5)
pyautogui.press("enter")
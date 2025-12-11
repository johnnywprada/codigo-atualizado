import pyautogui
import time

# Lista das suas IAs na ordem das abas (1 a 5)
lista_ias = ["gemini", "chatgpt", "copilot", "deepseek", "qwen"]

# Pergunta o que vamos capturar agora para formatar o print corretamente
print("--- CAPTURA DE COORDENADAS ---")
tipo_coordenada = input("Qual o nome da variável? (ex: chat, enviar, primeiro_acesso): ")
print(f"\nIniciando captura para: '{tipo_coordenada}'")
print("Certifique-se que o navegador está aberto e na ordem correta.")
print("Você tem 5 segundos para clicar no navegador e se preparar...")
time.sleep(5)

# Dicionário para guardar os resultados temporariamente
resultados = {}

for i, ia_nome in enumerate(lista_ias):
    numero_aba = i + 1
    
    # Troca de aba
    pyautogui.hotkey("ctrl", str(numero_aba))
    print(f"\n--- Aba {numero_aba}: {ia_nome.upper()} ---")
    
    # Contagem regressiva para você posicionar o mouse
    for s in range(3, 0, -1):
        print(f"Capturando em {s}...", end="\r")
        time.sleep(1)
    
    # Captura a posição formatada (X, Y)
    x, y = pyautogui.position()
    
    # Salva formatado limpo: (123, 456)
    coord_formatada = f"({x}, {y})"
    resultados[ia_nome] = coord_formatada
    
    print(f"Capturado! -> {coord_formatada}           ") # Espaços para limpar a linha
    
    # Pequena pausa para você tirar a mão do mouse se precisar
    time.sleep(0.5)

# --- IMPRESSÃO DO RESULTADO FINAL ---
print("\n" + "="*40)
print(f"COPIE E COLE NO SEU ARQUIVO coordenadas.py")
print("="*40)
print(f"Categoria capturada: {tipo_coordenada}\n")

for ia, coord in resultados.items():
    # Formata a linha exata do dicionário
    # Exemplo: "chat": (123, 456), # gemini
    print(f'        "{tipo_coordenada}": {coord}, # {ia}')

print("\n" + "="*40)
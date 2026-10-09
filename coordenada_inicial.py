import pyautogui
import keyboard
import time
import os

lista_abas = [
    "Gemini (Nerd)", "ChatGPT (Nerd)", "Copilot (Nerd)", 
    "DeepSeek (Nerd)", "Qwen (Nerd)", "DeepSeek (Prova)", "DeepSeek (Votos)"
]

print("--- AUXILIAR DE MAPEAMENTO DE INICIALIZAÇÃO ---")
print("Deixe o Edge aberto com as 7 abas carregadas na ordem correta.")
print("Pressione 'ENTER' para começar a captura...")
keyboard.wait("enter")

coordenadas_capturadas = []

for i, nome in enumerate(lista_abas):
    pyautogui.hotkey("ctrl", str(i + 1))
    time.sleep(0.5)
    
    print(f"Aba {i + 1} - {nome}: Posicione o mouse no campo de chat e pressione ESPAÇO...", end="", flush=True)
    keyboard.wait("space")
    
    coord = pyautogui.position()
    coordenadas_capturadas.append(coord)
    print(f" OK -> {coord}")
    time.sleep(0.3)

print("\n" + "="*50)
print("ATUALIZE SUAS COORDENADAS NO SCRIPT PRINCIPAL:")
for i, nome in enumerate(lista_abas):
    print(f"{nome}: {coordenadas_capturadas[i]}")
print("="*50)
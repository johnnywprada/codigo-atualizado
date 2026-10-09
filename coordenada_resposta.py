import pyautogui
import keyboard
import time

# Configuração base das IAs e da ordem das abas
ias_config = [
    {"nome": "Gemini", "aba": "1"},
    {"nome": "ChatGPT", "aba": "2"},
    {"nome": "Copilot", "aba": "3"},
    {"nome": "DeepSeek", "aba": "4"},
    {"nome": "Qwen", "aba": "5"}
]

# A ordem exata dos elementos que você precisa clicar em cada tela
chaves_coordenadas = ["chat", "enter", "fim", "copy"]

bots_ia_final = []

print("--- MAPEAMENTO SEQUENCIAL DE COORDENADAS ---")
print("INSTRUÇÕES:")
print("1. O script abrirá a primeira aba.")
print(f"2. Para cada IA, você capturará sequencialmente: {', '.join(chaves_coordenadas)}.")
print("3. Posicione o mouse no alvo e pressione 'ESPAÇO' para registrar.")
print("-" * 50)
print("Pressione 'ENTER' quando o navegador estiver em foco para iniciar...")

# Aguarda o gatilho inicial
keyboard.wait("enter")

for ia in ias_config:
    # Navega para a aba da IA atual
    pyautogui.hotkey("ctrl", ia["aba"])
    time.sleep(0.5) # Pausa técnica para garantir a renderização visual da aba
    
    print(f"\n[{ia['nome'].upper()} - ABA {ia['aba']}]")
    
    # Inicia o dicionário com os dados estáticos
    ia_dados = {"nome": ia["nome"], "aba": ia["aba"]}
    
    # Loop para capturar cada botão necessário nesta tela
    for chave in chaves_coordenadas:
        print(f"  -> Posicione no alvo para '{chave}' e pressione ESPAÇO...", end="", flush=True)
        
        keyboard.wait("space") # Trava a execução até você apertar espaço
        
        x, y = pyautogui.position()
        ia_dados[chave] = (x, y)
        print(f" OK: ({x}, {y})")
        
        time.sleep(0.3) # Debounce para evitar que um toque longo no espaço registre duas coordenadas
        
    bots_ia_final.append(ia_dados)

# --- SAÍDA FORMATADA ---
print("\n" + "="*80)
print("CÓDIGO GERADO - COPIE E SUBSTITUA A VARIÁVEL NO SEU SCRIPT PRINCIPAL:")
print("="*80)

print("bots_ia = [")
for i, bot in enumerate(bots_ia_final):
    # Formatação limpa do dicionário com vírgula no final, exceto no último item
    virgula = "," if i < len(bots_ia_final) - 1 else ""
    print(f"    {bot}{virgula}")
print("]")

print("="*80)
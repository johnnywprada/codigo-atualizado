import pyautogui

dicionario = {"IA 1": "01", "IA 2": "02", "IA 3": "03"}

for nome, dados in dicionario.items():
    # --- ÁREA DE REPETIÇÃO (DENTRO DO FOR) ---
    print(f"Começando a {nome}")  #<-- Roda 3 vezes~
    print(f"segue os número: {dados}")
    
print(pyautogui.position())
# --- ÁREA FORA DO LOOP (SEM INDENTAÇÃO) ---
print("Acabou tudo!")             #<-- Roda SÓ UMA VEZ, no final.
import pyautogui
import time
import pyperclip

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



pyperclip.copy(texto_resposta_nerd)
aguard=(1)
gemini=(621, 368)
gemini2=(712, 460) #se precisar
chatgpt=(596, 368)
copilot=(430, 367)
deepseek=(508, 364)
qwen=(570, 326)
inicio=(318, 53)
vscode = (377, 755)

pyautogui.PAUSE=1.5

#Inicio
pyautogui.press("win")
time.sleep(aguard)
pyautogui.write("Microsoft Edge")
pyautogui.press("enter")
time.sleep(aguard)
pyautogui.click(inicio)
time.sleep(5)

#Gemini
pyautogui.write("https://gemini.google.com/app")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#ChatGPT
pyautogui.write("https://chatgpt.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#Copilot
pyautogui.write("https://copilot.microsoft.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#deepseek
pyautogui.write("https://chat.deepseek.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#Qween
pyautogui.write("https://chat.qwen.ai/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#deepseek
pyautogui.write("https://chat.deepseek.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#deepseek
pyautogui.write("https://chat.deepseek.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")


time.sleep(3)

#Gemini
pyautogui.hotkey("ctrl","1")
pyautogui.click(gemini)
# pyautogui.click(gemini2)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#ChatGPT
pyautogui.hotkey("ctrl","2")
pyautogui.click(chatgpt)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#Copilot
pyautogui.hotkey("ctrl","3")
pyautogui.click(copilot)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#deepseek
pyautogui.hotkey("ctrl","4")
pyautogui.click(deepseek)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#Qwen
pyautogui.hotkey("ctrl","5")
pyautogui.click(qwen)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#comando para ia que irá montar a prova
pyperclip.copy(texto_montar_prova)

#deepseek
pyautogui.hotkey("ctrl","6")
pyautogui.click(deepseek)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")

#comando para ia que irá consolidar os votos
pyperclip.copy(texto_consolidar_votos)

#deepseek
pyautogui.hotkey("ctrl","7")
pyautogui.click(deepseek)
pyautogui.hotkey('ctrl', 'v')
time.sleep(aguard)
pyautogui.press("enter")


time.sleep(1)
pyautogui.click(vscode)
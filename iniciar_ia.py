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

Entendido? AGUARDARe o HTML."""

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

AGUARDARe as questões."""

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

Apenas o relatório, sem conversas. AGUARDARe eu colar as respostas."""

NAVEGADOR_TEXT = "Microsoft Edge"

pyperclip.copy(texto_resposta_nerd)


AGUARDAR = 1
PESQUISA_INICIO = (318, 53)
VSCODE = (377, 755)
COLAR_RESP = ('ctrl', 'v')
ENVIAR = 'enter'
CARREGAR_PAGINA = 3.5


IAS_ABERTURA = {

"GEMINI": {
    "site": "https://gemini.google.com/app", "mouse": (859, 456), "aba": "1"
           },
"CHATGPT": {
    "site": "https://chatgpt.com/", "mouse":(827, 452), "aba": "2"
            },
"COPILOT": {
    "site": "https://copilot.microsoft.com/", "mouse": (723, 457), "aba": "3"
    },
"DEEPSEEK": {
    "site": "https://chat.deepseek.com/", "mouse": (841, 461), "aba": "4"
    },
"QWEEN": {
    "site": "https://chat.qwen.ai/", "mouse": (702, 386), "aba": "5"
   },
"DEEPSEEK_MONTAR_PROVA": {
    "site": "https://chat.deepseek.com/", "aba": "6"
   },
"DEEPSEEK_CONSOLIDAR_VOTOS": {
    "site": "https://chat.deepseek.com/", "aba": "7"
   }
}

pyautogui.PAUSE=0.5

#PESQUISA_INICIO
pyautogui.press("win")
time.sleep(AGUARDAR)
pyperclip.copy(NAVEGADOR_TEXT)
pyautogui.hotkey(*COLAR_RESP)
pyautogui.press(ENVIAR)
time.sleep(AGUARDAR)
pyautogui.click(PESQUISA_INICIO)
time.sleep(1)



for nome, dados in IAS_ABERTURA.items():

    print(f"Abrindo o CHATBOT: {nome}...")
    pyperclip.copy(dados["site"])
    pyautogui.hotkey(*COLAR_RESP)
    pyautogui.press(ENVIAR)
    pyautogui.hotkey('ctrl', 't')
pyautogui.hotkey('ctrl', 'w')

print("Abertura de CHATBOT finalizado!")


time.sleep(3)
pyperclip.copy(texto_resposta_nerd)

# Lista de quem NÃO deve rodar neste loop
ignorar = ["DEEPSEEK_MONTAR_PROVA", "DEEPSEEK_CONSOLIDAR_VOTOS"]

for nome, dados in IAS_ABERTURA.items():

    if nome in ignorar:
        continue
    print(f"Prerando as repostas do CHATBOT: {nome}...")
    pyautogui.hotkey('ctrl', dados["aba"])
    time.sleep(CARREGAR_PAGINA)
    pyautogui.click(dados["mouse"])
    pyautogui.hotkey(*COLAR_RESP)
    time.sleep(AGUARDAR)
    pyautogui.press(ENVIAR)


#deepseek montar prova
pyperclip.copy(texto_montar_prova)
print("Preparando o CHATBOT para montar a prova")
pyautogui.hotkey('ctrl', IAS_ABERTURA["DEEPSEEK_MONTAR_PROVA"]["aba"])
pyautogui.click(IAS_ABERTURA["DEEPSEEK"]["mouse"])
pyautogui.hotkey(*COLAR_RESP)
time.sleep(AGUARDAR)
pyautogui.press(ENVIAR)


#deepseek consolidar votos
print("Preparando o CHATBOT pra consolidar votos")
pyperclip.copy(texto_consolidar_votos)
pyautogui.hotkey('ctrl', IAS_ABERTURA["DEEPSEEK_CONSOLIDAR_VOTOS"]["aba"])
pyautogui.click(IAS_ABERTURA["DEEPSEEK"]["mouse"])
pyautogui.hotkey(*COLAR_RESP)
time.sleep(AGUARDAR)
pyautogui.press(ENVIAR)


time.sleep(1)
pyautogui.click(VSCODE)

import pyautogui
import time
import pyperclip

#Este código tem como finalidade dar "ctrl + v" nas pequisas dos sites de IA e mostrar cada um deles
    #para que eu possa visualizar as repostas.

#Pausas e rolagem de tela.
pauseimage = 3
fimtela = -999999999
pausetela = 0.5

#ChatIA
gemini_chat = (596, 579)
chatgpt_chat = (432, 655)
copilot_chat = (443, 595)
deepseek_chat = (550, 589)
qwen_chat = (529, 580)

#EnterIA
gemini_enter = (1183, 635)
chatgpt_enter = (1171, 664)
copilot_enter = (1044, 644)
deepseek_enter = (1169, 657)
qwen_enter = (1186, 656)

#FimTelaIa
gemini_fim = (418, 374)
chatgpt_fim = (381, 324)
copilot_fim = (285, 346)
deepseek_fim = (391, 291)
qwen_fim = (392, 237)

#Copiar Resosta
gemini_copy = (613, 489)
chatgpt_copy = (437, 475)
copilot_copy = (466,525)
deepseek_copy = (442, 520)
qwen_copy = (459,416)

#Tela Navegador e VSCODE e FMU
navegador = (288, 745)
vscode = (377, 755)
fmu_navegador = (328, 741)
# fmu_aba = "ctrl", "3"

#Clicar no navegador Edge
pyautogui.click(navegador)

#Pausa de 5 milésimos a cada comando para dar tempo de carregar as páginas corretamente
pyautogui.PAUSE=0.5

#GEMINI (site na aba 1)
pyautogui.hotkey("ctrl", "1")
time.sleep(pausetela)
pyautogui.click(gemini_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(gemini_enter)


#CHAT GPT (site na aba 2)
pyautogui.hotkey("ctrl", "2")
time.sleep(pausetela)
pyautogui.click(chatgpt_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(chatgpt_enter)


#COPILOT (site na aba 3)
pyautogui.hotkey("ctrl", "3")
time.sleep(pausetela)
pyautogui.click(copilot_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(copilot_enter)


#DEEPSEEK (site na aba 4)
pyautogui.hotkey("ctrl", "4")
time.sleep(1)
pyautogui.click(deepseek_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(deepseek_enter)


#QWEN (site na aba 5)
pyautogui.hotkey("ctrl", "5")
time.sleep(pausetela)
pyautogui.click(qwen_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(qwen_enter)


#Aguardar para começar a me mostrar os sites, para que eu possa visualizar as repostas
time.sleep(15)
respost = 1
carrega_resposta = 5


pyautogui.hotkey("ctrl", "1")
time.sleep(carrega_resposta)
pyautogui.click(gemini_fim)
pyautogui.press("end")
pyautogui.click(gemini_copy)
pyautogui.hotkey('ctrl', '7')
pyautogui.click(deepseek_chat)
pyautogui.write("Resposta do GEMINI É:")
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('ctrl', 'v')
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('shift', 'enter')

time.sleep(respost)
pyautogui.hotkey("ctrl", "2")
time.sleep(carrega_resposta)
pyautogui.click(chatgpt_fim)
pyautogui.press("end")
pyautogui.click(chatgpt_copy)
pyautogui.hotkey('ctrl', '7')
pyautogui.write("Resposta do chatgpt É:")
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('ctrl', 'v')
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('shift', 'enter')

time.sleep(respost)
pyautogui.hotkey("ctrl", "3")
time.sleep(carrega_resposta)
pyautogui.click(copilot_fim)
pyautogui.press("end")
pyautogui.click(copilot_copy)
pyautogui.hotkey('ctrl', '7')
pyautogui.write("Resposta do copilot É:")
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('ctrl', 'v')
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('shift', 'enter')

time.sleep(respost)
pyautogui.hotkey("ctrl", "4")
time.sleep(carrega_resposta)
pyautogui.click(deepseek_fim)
pyautogui.press("end")
pyautogui.click(deepseek_copy)
pyautogui.hotkey('ctrl', '7')
pyautogui.write("Resposta do deepseek É:")
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('ctrl', 'v')
pyautogui.hotkey('shift', 'enter')
pyautogui.hotkey('shift', 'enter')

time.sleep(respost)
pyautogui.hotkey("ctrl", "5")
time.sleep(carrega_resposta)
pyautogui.click(qwen_fim)
pyautogui.press("end")
pyautogui.click(qwen_copy)
pyautogui.hotkey('ctrl', '7')
pyautogui.write("Resposta do QWEEN É:")
pyautogui.hotkey('ctrl', 'v')
pyautogui.hotkey('shift', 'enter')
time.sleep(respost)
pyautogui.click(deepseek_enter)


time.sleep(1)
pyautogui.click(fmu_navegador)
# pyautogui.hotkey(fmu_aba)
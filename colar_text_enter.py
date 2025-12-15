import pyautogui
import time

#Este código tem como finalidade dar "ctrl + v" nas pequisas dos sites de IA e mostrar cada um deles
    #para que eu possa visualizar as repostas.

#Pausas e rolagem de tela.
pauseimage = 0.5
fimtela = -999999999
pausetela = 0.5

#ChatIA
gemini_chat = (596, 579)
chatgpt_chat = (432, 655)
copilot_chat = (443, 595)
deepspeek_chat = (550, 589)
qwen_chat = (527, 520)

#EnterIA
gemini_enter = (1183, 635)
chatgpt_enter = (1171, 664)
copilot_enter = (1044, 644)
deepspeek_enter = (1169, 657)
qwen_enter = (1055, 596)

#FimTelaIa
gemini_fim = (418, 374)
chatgpt_fim = (381, 324)
copilot_fim = (285, 346)
deepspeek_fim = (391, 291)
qwen_fim = (248, 323)

#Tela Navegador e VSCODE e FMU
navegador = (288, 745)
vscode = (377, 755)
fmu_navegador = (1034, 746)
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
pyautogui.click(deepspeek_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(deepspeek_enter)


#QWEN (site na aba 5)
pyautogui.hotkey("ctrl", "5")
time.sleep(pausetela)
pyautogui.click(qwen_chat)
pyautogui.hotkey("ctrl","v")
time.sleep(pauseimage)
pyautogui.click(qwen_enter)


#Aguardar para começar a me mostrar os sites, para que eu possa visualizar as repostas
time.sleep(5)
respost = 1
carrega_resposta = 0.3

pyautogui.hotkey("ctrl", "1")
time.sleep(carrega_resposta)
pyautogui.click(gemini_fim)
pyautogui.press("end")
time.sleep(respost)
pyautogui.hotkey("ctrl", "2")
time.sleep(carrega_resposta)
pyautogui.click(chatgpt_fim)
pyautogui.press("end")
time.sleep(respost)
pyautogui.hotkey("ctrl", "3")
time.sleep(carrega_resposta)
pyautogui.click(copilot_fim)
pyautogui.press("end")
time.sleep(respost)
pyautogui.hotkey("ctrl", "4")
time.sleep(carrega_resposta)
pyautogui.click(deepspeek_fim)
pyautogui.press("end")
time.sleep(respost)
pyautogui.hotkey("ctrl", "5")
time.sleep(carrega_resposta)
pyautogui.click(qwen_fim)
pyautogui.press("end")


time.sleep(1)
pyautogui.click(fmu_navegador)
# pyautogui.hotkey(fmu_aba)
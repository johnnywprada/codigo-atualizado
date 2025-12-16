import pyautogui
import time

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

#Tela Navegador e VSCODE e FMU
navegador = (288, 745)
vscode = (377, 755)
fmu_navegador = (328, 741)
# fmu_aba = "ctrl", "3"


pyautogui.click(navegador)
pyautogui.hotkey('ctrl', '6')
pyautogui.click(deepseek_chat)
pyautogui.hotkey('ctrl', 'v')
pyautogui.click(deepseek_enter)
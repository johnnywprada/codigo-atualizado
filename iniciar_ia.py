import pyautogui
import time


aguard=(1)
texto="Quiz repostas corretas e rapidas (retorna apenas a alternativa e o texto dela)"
gemini=(109, 207)
gemini2=(712, 460)
chatgpt=(656, 457)
copilot=(627, 452)
deepspeek=(652, 459)
qwen=(655, 445)
inicio=(280, 47)
vscode = (850, 887)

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

#DeepSpeek
pyautogui.write("https://chat.deepseek.com/")
pyautogui.press("enter")
pyautogui.hotkey("ctrl","t")

#Qween
pyautogui.write("https://chat.qwen.ai/")
pyautogui.press("enter")

time.sleep(3)

#Gemini
pyautogui.hotkey("ctrl","1")
pyautogui.click(gemini)
pyautogui.click(gemini2)
pyautogui.write(texto)
time.sleep(aguard)
pyautogui.press("enter")

#ChatGPT
pyautogui.hotkey("ctrl","2")
pyautogui.click(chatgpt)
pyautogui.write(texto)
time.sleep(aguard)
pyautogui.press("enter")

#Copilot
pyautogui.hotkey("ctrl","3")
pyautogui.click(copilot)
pyautogui.write(texto)
time.sleep(aguard)
pyautogui.press("enter")

#DeepSpeek
pyautogui.hotkey("ctrl","4")
pyautogui.click(deepspeek)
pyautogui.write(texto)
time.sleep(aguard)
pyautogui.press("enter")

#Qwen
pyautogui.hotkey("ctrl","5")
pyautogui.click(qwen)
pyautogui.write(texto)
time.sleep(aguard)
pyautogui.press("enter")


time.sleep(1)
pyautogui.click(vscode)
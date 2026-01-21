# bibliotecas = paotes de código

# Passo a passo do seu programa 
# Passo 1: Entrar no sistema da empresa  
# Passo 2: Fazer login
# Passo 3: Abrir a base de dados
# Passo 4: Cadastrar 1 produto
# Passo 5: Repetir o passo 4 até acabar a lista de produtos

import pyautogui
import time

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta uma teclaCamisac    c3  27.5Hashtag     
# pyautogui.hotkey -> aperta um atalho (hotkey)

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
# Passo 1: Entrar no sistema da empresa  
# abriria o navegador
pyautogui.press("win")
pyautogui.press("edge")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(3)

# Passo 2: Fazer login
# clicar no campo de e-mail
pyautogui.click(x=670, y=402)
pyautogui.write("pythonimpressionadora.com.br")
pyautogui.press("tab") #passar para o próximo campo
pyautogui.write("sua senha")
pyautogui.press("tab") #passar para o próximo campo
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(2)     
# Passo 3: Abrir a base de dados
import pandas

table = pandas.read_csv("produtos.csv")
print(table)
for linha in table.index:
    # Passo 4: Cadastrar 1 produto
    #codigo
    pyautogui.click(x=365, y=521) #clicar no campo do código
    codigo = str(table.loc[linha, "codigo"])   
    
    pyautogui.write(codigo)
    pyautogui.press("tab") #passar para o proximo campo

    # marca
    marca = str(table.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    # tipo
    tipo = str(table.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    # categoria
    categoria = str(table.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preco
    preco = str(table.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo
    custo = str(table.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    # obs
    obs = str(table.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") #passar para o botao enviar

    pyautogui.press("enter")
    # voltar para o inicio da tela
    pyautogui.scroll(5000)

# Passo 5: Repetir o passo 4 até acabar a lista de produtos


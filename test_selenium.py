# documentação do selenium : https://selenium-python.readthedocs.io/
from selenium import webdriver
import time

# abrir o navegador 
navegador = webdriver.Chrome()

# acessar um site
navegador.get("https://pt.wikipedia.org/wiki/Kylie_Jenner")

# colocar o navegador em tela cheia
navegador.maximize_window()

# selecionar um elemento na tela
logo_wiki = navegador.find_element("class name","mw-logo")

# clicar em um elemento
logo_wiki.click()

#encontrar varios elementos
lista_tamanho_texto = navegador.find_elements("class name", "cdx-label__label__text")

for botao in lista_tamanho_texto:
    if "Escuro" in botao.text:
        botao.click()
        break

#navegando em outra aba
navegador.get("https://pt.wikipedia.org/wiki/Kendall_Jenner")

#escrever na navegacao
campo_de_pesquisa = navegador.find_element("class name", "cdx-text-input__input")
campo_de_pesquisa.send_keys("Kris Jenner")
campo_de_pesquisa.click()

# durar mais tempo na tela
time.sleep(10)
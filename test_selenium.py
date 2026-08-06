import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

try:
    print("Iniciando o navegador Chrome...")
    navegador = webdriver.Chrome()

    print("Acessando a Wikipedia (Kylie Jenner)...")
    navegador.get("https://pt.wikipedia.org/wiki/Kylie_Jenner")
    navegador.maximize_window()

    wait = WebDriverWait(navegador, 10)

    # Clica na logo da Wikipedia
    logo_wiki = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "mw-logo"))
    )
    logo_wiki.click()

    # Procura o botão 'Escuro' (garantindo espera do carregamento)
    print("Tentando alterar o tema...")
    time.sleep(2)  # Pausa simples para aguardar animação do menu
    lista_tamanho_texto = navegador.find_elements(
        By.CLASS_NAME, "cdx-label__label__text"
    )

    for botao in lista_tamanho_texto:
        if "Escuro" in botao.text:
            botao.click()
            print("Tema 'Escuro' selecionado com sucesso!")
            break

    # Navega para Kendall Jenner
    print("Acessando a página da Kendall Jenner...")
    navegador.get("https://pt.wikipedia.org/wiki/Kendall_Jenner")

    # Localiza o campo de busca
    campo_de_pesquisa = wait.until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "cdx-text-input__input")
        )
    )

    # Interação no Terminal com o Usuário
    pesquisa = input("Escreva o que deseja pesquisar na Wikipedia: ")
    campo_de_pesquisa.send_keys(pesquisa)
    campo_de_pesquisa.send_keys(Keys.ENTER)

    print("Pesquisa enviada! Aguardando resultado...")
    time.sleep(10)

except Exception as e:
    print(f"\n Ocorreu um erro durante a execução: {e}")

finally:
    input("\nPressione ENTER para fechar o programa...")
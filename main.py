import requests

from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import  TimeoutException
import time


FORMULARIO_RENTAS = "https://docs.google.com/forms/d/e/1FAIpQLScyZqFnqSfety3z_AKYIqyCWL4fMEhD90x3GSEkJl4NVlE8yA/viewform?usp=dialog"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "es-CO,es;q=0.9,en;q=0.8",
}

url = "https://appbrewery.github.io/Zillow-Clone/"

respuesta = requests.get(url, headers=headers)

respuesta.encoding = "utf-8"

soup = BeautifulSoup(respuesta.text, "html.parser")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)
driver.get(FORMULARIO_RENTAS)



precios = []
for p in soup.find_all("span", {"data-test": "property-card-price"}):

    price = (
        p.getText()
        .replace("+/mo", "")
        .replace("/mo", "")
        .replace("+ 1bd", "")
        .replace("+ 1 bd", "")
        .strip()
    )
    precios.append(price)
    #print(price)

print(precios)
direcciones = []

for d in soup.find_all("address", {"data-test": "property-card-addr"}):
    direccion = d.getText().replace("\n", "").replace("|", "").strip()
    direcciones.append(direccion)

print(direcciones)

links = []

for l in soup.find_all("a", {"data-test": "property-card-link"}):
    link = l.get("href")
    links.append(link)

print(links)

links_limpios = list(dict.fromkeys(links))
assert len(precios) == len(direcciones) == len(links_limpios)
lista_propiedades = []
# Verifica que todas tengan la misma longitud antes de recorrer
for precio, direccion, link in zip(precios, direcciones, links_limpios):
    lista_propiedades.append({
        "direccion": direccion,
        "precio": precio,
        "link": link,
    })

print(lista_propiedades)

for indice, prop in enumerate(lista_propiedades, start=1):
    try:
        driver.get(FORMULARIO_RENTAS)

        inputs = wait.until(
            EC.visibility_of_all_elements_located((By.CSS_SELECTOR, "input[type='text']"))
        )

        inputs[0].send_keys(prop["direccion"])
        inputs[1].send_keys(prop["precio"])
        inputs[2].send_keys(prop["link"])

        boton_enviar = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[normalize-space()='Enviar' or normalize-space()='Submit']/ancestor::*[self::div or self::span][1]")
            )
        )
        boton_enviar.click()
        print(f"Enviada {indice}/{len(lista_propiedades)}: {prop['direccion']}")
        time.sleep(1.5)

    except TimeoutException:
        print(f"Tiempo agotado en la propiedad {indice}: {prop['direccion']}")
        time.sleep(2)



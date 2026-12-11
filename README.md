🏠 Automatización de Entrada de Datos de Propiedades (Web Scraping + Selenium)

Proyecto en Python que extrae automáticamente información de propiedades en renta desde un clon de Zillow y registra cada listado en un formulario de Google Forms para consolidar los datos en una hoja de cálculo de Google Sheets.

🚀 Funcionalidades Principales

Web Scraping y Limpieza de Datos: Extrae precios, direcciones y enlaces de 44 propiedades utilizando requests y BeautifulSoup.

Normalización de Información:

Limpia sufijos y caracteres extra en los precios (/mo, +/mo, + 1bd).

Elimina saltos de línea y barras (|) en las direcciones.

Filtra enlaces duplicados manteniendo el orden original de los registros.

Validación de Integridad: Verifica mediante assert que la cantidad de precios, direcciones y enlaces coincida antes de procesar el lote.

Automatización de Formularios: Utiliza Selenium con esperas explícitas (WebDriverWait) y manejo de excepciones (TimeoutException) para completar y enviar automáticamente cada propiedad en Google Forms.

🛠️ Tecnologías Utilizadas

Python 3

BeautifulSoup4 (bs4): Análisis y extracción de datos HTML.

Requests: Peticiones HTTP para obtener el contenido de la página.

Selenium WebDriver: Automatización del navegador Chrome y envío de formularios.

Google Forms & Google Sheets: Almacenamiento estructurado de los resultados.

📋 Requisitos Previos

Tener instalado Python 3.10+.

Tener instalado el navegador Google Chrome.

Contar con un formulario de Google Forms con tres campos de respuesta corta en el siguiente orden:

Dirección de la propiedad

Precio mensual

Enlace de la propiedad

⚙️ Instalación y Uso

Clonar el repositorio:

git clone https://github.com/RiosGustavo/Automatizacion-de-trabajo-de-entrada-de-datos.git
cd Automatizacion-de-trabajo-de-entrada-de-datos


Crear y activar un entorno virtual (opcional pero recomendado):

python -m venv .venv
# En Windows:
.venv\Scripts\activate


Instalar las dependencias:

pip install requests beautifulsoup4 selenium


Configurar el enlace del formulario:
En main.py, reemplaza la URL de la constante FORMULARIO_RENTAS por el enlace de vista pública (/viewform) de tu propio Google Form.

Ejecutar el script:

python main.py


📂 Estructura del Proyecto

├── main.py          # Script principal de scraping y automatización con Selenium
├── .gitignore       # Archivos y carpetas excluidos del control de versiones
└── README.md        # Documentación del proyecto


✨ Aprendizajes Clave

Uso de esperas explícitas (visibility_of_all_elements_located y element_to_be_clickable) para evitar errores de sincronización en páginas dinámicas.

Selección de elementos resilientes en formularios web modernos sin depender de rutas XPATH absolutas frágiles.

Manejo de errores en procesamiento por lotes mediante bloques try / except.
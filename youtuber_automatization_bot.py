import datetime
import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# --- Configuración General ---
# El ChromeDriver ahora se gestiona automáticamente con webdriver-manager
BASE_URL = "https://www.youtube.com/"
TEMP_MAIL_URL = "https://temp-mail.org/"
OUTPUT_FILE = "registro_usuario.txt"

# Datos de usuario de ejemplo (puedes hacerlos dinámicos si lo necesitas)
NOMBRE = "Automatest"
APELLIDO = "Selenium"
PASSWORD = "Password.Segura123!" # Google requiere símbolos
GENERO_OPTIONS = ["Femenino", "Masculino", "Prefiero no decirlo"] # Ajustado a las opciones reales de Google

# --- Funciones Auxiliares ---

def generar_fecha_nacimiento_valida():
    """Genera una fecha de nacimiento para una persona entre 20 y 70 años."""
    today = datetime.date.today()
    # Calcular rangos de años
    min_year = today.year - 70
    max_year = today.year - 20

    year = random.randint(min_year, max_year)
    month = random.randint(1, 12)
    # Ajustar el día para meses con menos días
    if month in [4, 6, 9, 11]:
        day = random.randint(1, 30)
    elif month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0): # Año bisiesto
            day = random.randint(1, 29)
        else:
            day = random.randint(1, 28)
    else:
        day = random.randint(1, 31)
    
    return str(day), str(month), str(year)

def guardar_datos(data_dict):
    """Guarda los datos proporcionados en un archivo de texto."""
    with open(OUTPUT_FILE, "a") as f:
        f.write("--- Nuevo Registro ---\n")
        for key, value in data_dict.items():
            f.write(f"{key}: {value}\n")
        f.write("-" * 25 + "\n\n")

# --- Funciones de Automatización ---

def iniciar_navegador():
    """Inicia el navegador y devuelve el objeto WebDriver."""
    # --- Opciones para hacer que Selenium sea menos detectable ---
    chrome_options = webdriver.ChromeOptions()
    # Establece un User-Agent de un navegador común
    user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36'
    chrome_options.add_argument(f'user-agent={user_agent}')
    # Oculta las banderas de automatización
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--disable-infobars")

    # webdriver-manager se encarga de descargar y gestionar el driver correcto
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    return driver

def navegacion_inicial(driver):
    """Abre la URL principal y comienza el proceso de registro."""
    driver.get(BASE_URL)
    print(f"Navegando a: {BASE_URL}")

    # --- MANEJO DEL DIÁLOGO DE CONSENTIMIENTO DE COOKIES ---
    # Este diálogo puede bloquear la interacción con otros botones.
    try:
        # Usamos un selector muy específico y esperamos un máximo de 10 segundos.
        consent_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Aceptar el uso de cookies y otros datos para las finalidades descritas']"))
        )
        consent_button.click()
        print("Diálogo de consentimiento de cookies aceptado.")
        time.sleep(2) # Pequeña pausa para que la página se estabilice.
    except Exception:
        print("No se encontró el diálogo de consentimiento o ya fue aceptado. Continuando...")

    # El selector anterior era frágil. Este nuevo selector busca el enlace que lleva
    # a la página de cuentas de Google, que es la función del botón "Acceder".
    # Es mucho más robusto frente a cambios de texto o estructura interna del botón.
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'accounts.google.com')]"))
    ).click()
    print("Clic en 'Acceder'.")

    WebDriverWait(driver, 20).until(
        # Se mejora el selector para apuntar al botón que contiene el texto, no solo al texto. Es más robusto.
        EC.element_to_be_clickable((By.XPATH, "//button[.//span[contains(., 'Crear cuenta')]]"))
    ).click()
    print("Clic en 'Crear cuenta'.")

    # El selector anterior tenía un error de texto ("mi").
    # Este nuevo selector busca el elemento <li> (el ítem del menú) que contiene el <span> con el texto correcto.
    time.sleep(random.uniform(0.5, 1.5)) # Pequeña pausa para que aparezca el menú desplegable
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//li[.//span[text()='Para uso personal']]"))
    ).click()
    print("Clic en 'Para uso personal'.")
    time.sleep(random.uniform(1.5, 2.5)) # Pausa crucial para asegurar que la página de nombre/apellido cargue.

def rellenar_datos_personales_parte1(driver, nombre, apellido):
    """Rellena los campos de nombre y apellido."""
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "firstName"))
    ).send_keys(nombre)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Rellenado Nombre: {nombre}")

    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "lastName"))
    ).send_keys(apellido)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Rellenado Apellido: {apellido}")

    # Usamos un selector más robusto para el botón "Siguiente"
    driver.find_element(By.XPATH, "//button[.//span[contains(text(), 'Siguiente')]]").click()
    print("Clic en 'Siguiente' (datos personales parte 1).")

def rellenar_datos_personales_parte2(driver):
    """Rellena la fecha de nacimiento y género."""
    day, month, year = generar_fecha_nacimiento_valida()
    selected_gender = random.choice(GENERO_OPTIONS)

    # Día
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.ID, "day"))
    ).send_keys(day)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Rellenado Día: {day}")

    # Mes (es un menú desplegable personalizado, no un <select>)
    month_dropdown = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.ID, "month"))
    )
    month_dropdown.click()
    time.sleep(random.uniform(1, 2))
    print("Desplegando menú de Mes.")
    # Esperar y hacer clic en la opción correcta usando su data-value
    month_option_xpath = f"//li[@data-value='{month}']"
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, month_option_xpath))
    ).click()
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Rellenado Mes: {month}")

    # Año
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.ID, "year"))
    ).send_keys(year)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Rellenado Año: {year}")

    # Género (también es un menú desplegable personalizado)
    gender_dropdown = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.ID, "gender"))
    )
    gender_dropdown.click()
    time.sleep(random.uniform(1, 2))
    print("Desplegando menú de Género.")
    gender_option_xpath = f"//li[.//span[text()='{selected_gender}']]"
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, gender_option_xpath))
    ).click()
    print(f"Rellenado Género: {selected_gender}")
    time.sleep(random.uniform(0.5, 1.2))

    driver.find_element(By.XPATH, "//button[.//span[contains(text(), 'Siguiente')]]").click()
    print("Clic en 'Siguiente' (datos personales parte 2).")
    return {"day": day, "month": month, "year": year, "gender": selected_gender}

def obtener_correo_temporal(driver):
    """Abre temp-mail.org, espera a que se genere un correo válido y lo devuelve."""
    time.sleep(random.uniform(1, 2.5))
    driver.execute_script(f"window.open('{TEMP_MAIL_URL}', '_blank');")
    driver.switch_to.window(driver.window_handles[1]) # Cambia a la nueva pestaña
    time.sleep(random.uniform(1.5, 3))
    print(f"Navegando a: {TEMP_MAIL_URL}")

    print("Esperando a que se genere el correo temporal...")
    try:
        # Esperamos explícitamente hasta que el valor del campo de correo contenga un '@'
        # y no la palabra "loading". Esto evita tomar el texto de carga.
        wait = WebDriverWait(driver, 60)  # Aumentamos la espera a 60 segundos

        def email_has_been_generated(d):
            """Comprueba si el campo de correo tiene un valor que parece un email."""
            email_value = d.find_element(By.ID, "mail").get_attribute("value")
            if email_value and "@" in email_value and "loading" not in email_value:
                return email_value  # Devuelve el email (valor "truthy") para terminar la espera
            return False  # Devuelve False para continuar esperando

        email_address = wait.until(email_has_been_generated)

        print(f"Correo temporal obtenido: {email_address}")
        return email_address
    except Exception as e:
        # Capturamos el error de timeout para dar un mensaje más claro.
        print("Error: No se pudo generar un correo temporal en 60 segundos.")
        # Tomamos una captura de pantalla para ayudar a depurar
        driver.save_screenshot("error_temp_mail.png")
        print("Se ha guardado una captura de pantalla como 'error_temp_mail.png'")
        raise e # Relanzamos la excepción para detener el script

def introducir_correo_en_registro(driver, email):
    """Vuelve a la pestaña de registro y pega el correo temporal."""
    time.sleep(random.uniform(1, 2))
    driver.switch_to.window(driver.window_handles[0]) # Vuelve a la primera pestaña
    print("Volviendo a la pestaña de registro.")
    
    email_input = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "Username")) # Google usa 'Username' para el correo
    )
    email_input.send_keys(email)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Pegado correo: {email}")

    driver.find_element(By.XPATH, "//button[.//span[contains(text(), 'Siguiente')]]").click()
    print("Clic en 'Siguiente' (después de introducir correo).")

def verificar_correo(driver):
    """Espera el código de verificación en temp-mail.org y lo copia."""
    time.sleep(random.uniform(4, 5))
    driver.switch_to.window(driver.window_handles[1]) # Vuelve a la pestaña de temp-mail
    print("Esperando el correo de verificación en temp-mail.org...")

    # Paso 1: Esperar a que el correo de Google aparezca en la lista y hacer clic.
    # El selector busca el elemento <li> que no está oculto y contiene el texto "Google".
    email_list_item = WebDriverWait(driver, 90).until( # Espera hasta 90 segundos
        EC.element_to_be_clickable((By.XPATH, "//div[@class='inbox-dataList']//li[not(contains(@class, 'hide')) and .//span[contains(text(), 'Google')]]"))
    )
    email_list_item.click()
    print("Correo de verificación de Google recibido y abierto.")
    time.sleep(random.uniform(2, 4)) # Simula tiempo de lectura del correo

    # Paso 2: Localizar y copiar el código numérico del cuerpo del correo.
    # El selector apunta al <div> que contiene el código, que es más específico.
    verification_code_element = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.XPATH, "//div[contains(@style, 'font-size: 24px') and contains(@style, 'font-weight: bold')]"))
    )

    verification_code = verification_code_element.text.strip()
    print(f"Código de verificación obtenido: {verification_code}")
    return verification_code

def introducir_codigo_verificacion(driver, code):
    """Vuelve a la pestaña de registro y pega el código de verificación."""
    driver.switch_to.window(driver.window_handles[0]) # Vuelve a la primera pestaña
    print("Volviendo a la pestaña de registro para introducir el código.")
    
    code_input = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "code")) # Google usa 'code' para el campo de verificación
    )
    code_input.send_keys(code)
    time.sleep(random.uniform(0.5, 1.2))
    print(f"Pegado código de verificación: {code}")

    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Siguiente')]"))
    ).click()
    print("Clic en 'Siguiente' (después de introducir el código).")

def crear_contrasena(driver, password):
    """Rellena los campos de contraseña y confirma."""
    password_input = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "Passwd")) # Google usa 'Passwd'
    )
    password_input.send_keys(password)
    time.sleep(random.uniform(0.5, 1.2))
    print("Contraseña introducida.")

    confirm_password_input = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.NAME, "PasswdAgain")) # Google usa 'PasswdAgain'
    )
    confirm_password_input.send_keys(password)
    time.sleep(random.uniform(0.5, 1.2))
    print("Contraseña confirmada.")

    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Siguiente')]"))
    ).click()
    print("Clic en 'Siguiente' (después de crear contraseña).")

def finalizar_registro(driver):
    """Revisa información y acepta privacidad."""
    # Omitir añadir teléfono (este paso puede aparecer)
    try:
        omitir_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Omitir']]"))
        )
        omitir_button.click()
        print("Paso de añadir teléfono omitido.")
        time.sleep(random.uniform(1, 2))
    except Exception:
        print("No se encontró el paso de añadir teléfono. Continuando...")

    # Revisión de información de la cuenta
    driver.find_element(By.XPATH, "//button[.//span[contains(text(), 'Siguiente')]]").click()
    print("Clic en 'Siguiente' (Revisar información).")

    # Privacidad y Condiciones
    # Puede ser necesario hacer scroll para ver el botón "Acepto"
    try:
        accept_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Acepto')]"))
        )
        # Si el botón no está en la vista, se hace scroll
        driver.execute_script("arguments[0].scrollIntoView(true);", accept_button)
        accept_button.click()
        print("Clic en 'Acepto' (Privacidad y Condiciones).")
    except Exception as e:
        print(f"Error al encontrar o hacer clic en 'Acepto', intentando scroll y reintento: {e}")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);") # Scroll hasta el final
        time.sleep(2) # Pequeña espera para que el scroll termine
        WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Acepto')]"))
        ).click()
        print("Clic en 'Acepto' (Privacidad y Condiciones) después de scroll.")

# --- Flujo Principal ---

def main():
    driver = None
    registered_data = {
        "Nombre": NOMBRE,
        "Apellido": APELLIDO,
        "Contraseña": PASSWORD
    }
    try:
        driver = iniciar_navegador()
        
        # 1. Navegación Inicial
        navegacion_inicial(driver)

        # 2. Datos del Usuario (Primera Parte)
        rellenar_datos_personales_parte1(driver, NOMBRE, APELLIDO)

        # 3. Datos del Usuario (Segunda Parte - Fecha de Nacimiento y Género)
        dob_gender_data = rellenar_datos_personales_parte2(driver)
        registered_data.update(dob_gender_data)

        # 4. Obtención y Uso del Correo Temporal
        # El flujo de Google ha cambiado y ahora pide el correo directamente,
        # por lo que el paso de "elegir correo existente" se ha eliminado.
        temp_email = obtener_correo_temporal(driver)
        registered_data["Correo Temporal"] = temp_email
        introducir_correo_en_registro(driver, temp_email)

        # 5. Verificación del Correo
        verification_code = verificar_correo(driver)
        registered_data["Código de Verificación"] = verification_code
        introducir_codigo_verificacion(driver, verification_code)

        # 6. Creación de Contraseña
        crear_contrasena(driver, PASSWORD)
        
        # 7. Revisión y Finalización
        finalizar_registro(driver)

        print("\n¡Registro completado exitosamente!")
        guardar_datos(registered_data)
        print(f"Datos guardados en {OUTPUT_FILE}")

    except Exception as e:
        print(f"\nOcurrió un error durante el proceso: {e}")
    finally:
        if driver:
            # Puedes optar por mantener el navegador abierto para depuración
            # input("Presiona Enter para cerrar el navegador...") 
            driver.quit()
            print("Navegador cerrado.")

if __name__ == "__main__":
    main()
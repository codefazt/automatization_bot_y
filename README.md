# Bot de Creación de Cuentas de YouTube

Este es un script de Python que utiliza la librería **Selenium** para automatizar por completo el proceso de creación de una nueva cuenta de Google/YouTube. El bot navega a través de las páginas de registro, genera datos de usuario aleatorios, utiliza un servicio de correo temporal para la verificación por código y, finalmente, guarda las credenciales de la cuenta creada en un archivo de texto.

## Características Principales

- **Automatización Completa**: Simula el flujo de registro de un usuario real en YouTube.
- **Gestión Automática del Driver**: Usa `webdriver-manager` para descargar y configurar automáticamente la versión correcta de ChromeDriver, compatible con el navegador Chrome instalado.
- **Técnicas Anti-Detección**: Implementa varias estrategias para reducir la probabilidad de ser detectado como un bot, como el uso de un User-Agent común y la inserción de pausas aleatorias para simular un comportamiento humano.
- **Verificación con Correo Temporal**: Se integra con `temp-mail.org` para obtener una dirección de correo electrónico desechable, esperar el correo de verificación de Google y extraer el código necesario para continuar.
- **Generación de Datos**: Crea datos de usuario aleatorios (nombre, apellido, fecha de nacimiento) para cada ejecución.
- **Manejo de Interfaz Dinámica**: Es capaz de interactuar con elementos web modernos, como diálogos de consentimiento de cookies y menús desplegables personalizados que no son etiquetas `<select>` estándar.
- **Registro de Cuentas**: Guarda los datos de la cuenta registrada (nombre, correo, contraseña, etc.) en el archivo `registro_usuario.txt` para su posterior consulta.

---

## Requisitos Previos

Antes de empezar, asegúrate de tener instalado lo siguiente en tu sistema:

- **Python 3.8 o superior**.
- El navegador **Google Chrome**.

---

## Guía de Instalación y Configuración

Sigue estos pasos en orden para configurar el entorno y ejecutar el script sin problemas.

### 1. Crear un Entorno Virtual

Es una práctica recomendada aislar las dependencias de cada proyecto. Abre una terminal o línea de comandos en la carpeta donde se encuentra el script y ejecuta:

```bash
# Reemplaza "python" con "python3" si es necesario en tu sistema (macOS/Linux)
python -m venv venv
```

Esto creará una carpeta llamada `venv` que contendrá una instalación de Python aislada.

### 2. Activar el Entorno Virtual

Antes de instalar las librerías, necesitas "activar" el entorno.

**En Windows (cmd.exe / PowerShell):**
```bash
.\venv\Scripts\activate
```

**En macOS y Linux (bash/zsh):**
```bash
source venv/bin/activate
```

Sabrás que el entorno está activado porque el nombre `(venv)` aparecerá al principio del prompt de tu terminal.

### 3. Instalar las Librerías

Con el entorno virtual activado, el siguiente paso es instalar las librerías que el script necesita para funcionar.

Primero, crea un archivo llamado `requirements.txt` en la misma carpeta del proyecto y pega el siguiente contenido dentro de él:

```txt
selenium
webdriver-manager
```

Ahora, instala estas librerías ejecutando el siguiente comando en tu terminal:

```bash
pip install -r requirements.txt
```

Este comando leerá el archivo y descargará e instalará las versiones correctas de `selenium` y `webdriver-manager` dentro de tu entorno virtual.

---

## Uso

Una vez que el entorno virtual esté activado y las dependencias instaladas, puedes ejecutar el bot con el siguiente comando:

```bash
python youtuber_automatization_bot.py
```

El script iniciará el navegador Chrome y comenzará el proceso de automatización. Podrás ver el progreso en la terminal a través de los mensajes impresos. Al finalizar con éxito, encontrarás un nuevo registro en el archivo `registro_usuario.txt`.

---

## ⚠️ Aviso Legal

Este script ha sido creado con fines exclusivamente educativos y para demostrar las capacidades de la automatización web con Selenium. La creación automatizada de cuentas puede violar los **Términos de Servicio** de Google y YouTube. El uso de este script es bajo tu propia responsabilidad.
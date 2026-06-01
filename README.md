# Documentación BI - Despliegue y Generación

Este repositorio contiene la configuración, los scripts y los archivos necesarios para generar y publicar la documentación del proyecto BI utilizando **MkDocs**, el tema **Material for MkDocs** y **mike** para el control de versiones.

## ⚙️ ¿Cómo funciona la generación de documentación?

El proyecto utiliza un sistema automatizado en Python para leer archivos y extraer su contenido hacia formato Markdown (`.md`), que posteriormente es renderizado por MkDocs.

* **`pbib2txt.py`**: Es el motor principal (parser). Se encarga de analizar los archivos internos de los reportes, extraer el modelo de datos, medidas, relaciones, páginas, etc., y convertirlos a documentos Markdown bien estructurados.
* **`multi_pbib2txt.py`**: Es un orquestador que facilita el trabajo con múltiples informes. Escanea todos los directorios que terminan en `*.Report` dentro del directorio raíz, invoca a `pbib2txt.py` en paralelo para cada uno de ellos, y finalmente compila la navegación global y la configuración central en el archivo `mkdocs.yml`.

Una vez que los scripts generan la carpeta `docs/` con todos los `.md`, MkDocs se encarga del resto.

---

## 🚀 Guía de Despliegue y Publicación

Para no interferir con las configuraciones globales de tu sistema, utilizamos un entorno virtual (`.venv`). Sigue estos pasos para instalar dependencias y publicar:

### 1. Preparar el entorno (Solo la primera vez)
Abre tu terminal (PowerShell) en la raíz de este proyecto y ejecuta:

```powershell
# Crear el entorno virtual
python -m venv .venv

# Activar el entorno virtual
.\.venv\Scripts\Activate.ps1

# Instalar las herramientas necesarias
pip install openai requests mkdocs mkdocs-material mkdocs-static-i18n mkdocs-glightbox mike
```
*(Nota: Si cierras la terminal, solo necesitarás volver a ejecutar el comando de activación `Activate.ps1` la próxima vez).*

### 2. Levantar el servidor en local (Para pruebas)
Si quieres previsualizar la documentación en tu propio ordenador antes de subirla a GitLab:

```powershell
# Asegúrate de tener el entorno activado
mkdocs serve
```
Esto abrirá un servidor local (normalmente en `http://127.0.0.1:8000`). Los cambios que hagas en los `.md` se verán reflejados automáticamente.

### 3. Empaquetar y versionar (mike)
En lugar de usar `mkdocs build`, utilizamos `mike` para mantener un historial de versiones (ej. 1.0, 2.0) en la misma página web.

Para crear una nueva versión (por ejemplo, la `1.0`) y marcarla como la principal (`latest`):

```powershell
# Genera la documentación y la etiqueta como versión 1.0 y latest
mike deploy --update-aliases 1.0 latest

# Establece la 1.0 como la versión por defecto a la que entran los usuarios
mike set-default 1.0
```
> **¿Qué hace esto?** `mike` construye el HTML final y lo guarda mágicamente en una rama oculta de Git llamada `gh-pages` en tu ordenador, sin ensuciar tu rama actual.

### 4. Publicar en GitLab
Por último, para que todo el mundo pueda ver la web, solo tienes que empujar (push) esa rama específica a GitLab:

```powershell
git push origin gh-pages
```

---

## 🏷️ Resumen de Gestión de Versiones con `mike`

`mike` te permite alojar múltiples versiones de la misma documentación. Aquí tienes los comandos más útiles:

- **Crear/Actualizar una versión nueva:** `mike deploy 2.0`
- **Asignar el alias "latest" a una versión:** `mike deploy --update-aliases 2.0 latest`
- **Cambiar la versión por defecto:** `mike set-default 2.0`
- **Eliminar una versión obsoleta:** `mike delete 1.0`
- **Ver las versiones publicadas actualmente:** `mike list`

Recuerda siempre ejecutar `git push origin gh-pages` después de usar `mike` si quieres que esos cambios se reflejen en el servidor remoto de GitLab.

# Crear un proyecto en Google Cloud y descargar client_secrets.json:

Ve a https://console.cloud.google.com/
.

1. Crea un proyecto nuevo (o usa uno existente).
2. Habilita la Google Drive API.
3. Ve a "APIs y servicios" → "Credenciales".
4. Crea un ID de cliente de OAuth 2.0 (tipo de aplicación: "Escritorio").
5. Descarga el archivo client_secrets.json.
6. Guarda ese archivo en el mismo directorio de tu script.

---
## ¿Cómo obtener el ID de la carpeta de Google Drive?
* Crea una carpeta en Google Drive.
* Abre esa carpeta y mira la URL, será algo así:
https://drive.google.com/drive/u/0/folders/1aB2Cd3EfGhiJKlmNOPqRS7t8UVwxyz9a
* La parte final (1aB2Cd3EfGhiJKlmNOPqRS7t8UVwxyz9a) es el ID de la carpeta.
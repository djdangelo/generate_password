import random
import string
import pyperclip
import os
import uuid
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
from dotenv import load_dotenv
from encrypt_decrypt import cargar_clave, encriptar_texto

load_dotenv()

def generar_contraseña(longitud=12, usar_mayusculas=True, usar_minusculas=True, usar_numeros=True, usar_simbolos=True):
    caracteres = ''
    
    if usar_mayusculas:
        caracteres += string.ascii_uppercase
    if usar_minusculas:
        caracteres += string.ascii_lowercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation
    
    if not caracteres:
        raise ValueError("Debes seleccionar al menos un tipo de carácter.")
    
    # Garantizar que al menos un carácter de cada tipo elegido esté en la contraseña
    contraseña = []
    if usar_mayusculas:
        contraseña.append(random.choice(string.ascii_uppercase))
    if usar_minusculas:
        contraseña.append(random.choice(string.ascii_lowercase))
    if usar_numeros:
        contraseña.append(random.choice(string.digits))
    if usar_simbolos:
        contraseña.append(random.choice(string.punctuation))

    # Completar con caracteres aleatorios hasta la longitud deseada
    while len(contraseña) < longitud:
        contraseña.append(random.choice(caracteres))
    
    random.shuffle(contraseña)
    return ''.join(contraseña)


def guardar_en_archivo(descripcion, contraseña, ruta_guardado):
    if not os.path.exists(ruta_guardado):
        os.makedirs(ruta_guardado)  # Crea el directorio si no existe

    clave = cargar_clave()
    
    contenido = f"Descripción: {descripcion}\nContraseña: {contraseña}"
    contenido_encriptado = encriptar_texto(contenido, clave)

    # escribir el contenido encriptado en el archivo

    nombre_archivo = os.path.join(ruta_guardado, f"{uuid.uuid4()}.txt")
    
    with open(nombre_archivo, "wb") as archivo:
        #archivo.write("====================================\n")
        #archivo.write(f"Descripción: {descripcion}\n")
        #archivo.write(f"Contraseña: {contraseña}\n")
        #archivo.write("====================================\n\n")
        #archivo.write("\n")
        #archivo.write("Datos encriptados: \n")
        archivo.write(contenido_encriptado)
    
    subir = input("¿Deseas subir este archivo a tu banco de contraseñas en Google Drive? (s/n): ").lower()
    if subir == 's':
        carpeta_id = input("🔐 Ingresa el ID de la carpeta de Google Drive donde quieres subirlo: ")
        if carpeta_id == None:
            carpeta_id = os.getenv("DRIVE_FOLDER_ID")
        subir_a_drive(nombre_archivo, f"{uuid.uuid4()}.txt", carpeta_id)
    
    print(f"📁 Contraseña guardada exitosamente en: {nombre_archivo}")

def subir_a_drive(ruta_archivo, nombre_archivo, carpeta_drive_id):
    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()  # Abre el navegador para autenticarte
    drive = GoogleDrive(gauth)

    archivo = drive.CreateFile({'title': nombre_archivo, 'parents': [{'id': carpeta_drive_id}]})
    archivo.SetContentFile(ruta_archivo)
    archivo.Upload()

    print(f"📤 Archivo '{nombre_archivo}' subido exitosamente a Google Drive.")

# Ejemplo de uso
if __name__ == "__main__":
    longitud_deseada = int(input("Longitud de la contraseña: "))
    descripcion = input("📝 Ingresa una descripción (cuenta, correo, usuario, etc.): ")
    ruta_guardado = input("📂 Ingresa la ruta donde guardar el archivo (ej: C:/Users/TuUsuario/Documentos): ")
    contraseña = generar_contraseña(longitud=longitud_deseada)
    pyperclip.copy(contraseña)
    print(f"Contraseña segura generada: {contraseña}")
    print("✅ La contraseña fue copiada al portapales.")
    guardar_en_archivo(descripcion, contraseña, ruta_guardado)
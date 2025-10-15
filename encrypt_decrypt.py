from cryptography.fernet import Fernet

def cargar_clave():
    with open("clave.key", "rb") as archivo_clave:
        return archivo_clave.read()

def encriptar_texto(texto, clave):
    fernet = Fernet(clave)
    return fernet.encrypt(texto.encode())

def desencriptar_texto(texto_encriptado, clave):
    fernet = Fernet(clave)
    return fernet.decrypt(texto_encriptado).decode()

def leer_y_desencriptar_archivo(ruta_archivo):
    clave = cargar_clave()
    
    with open(ruta_archivo, "rb") as archivo:
        contenido_encriptado = archivo.read()

    contenido = desencriptar_texto(contenido_encriptado, clave)
    print("🔓 Contenido desencriptado:")
    print(contenido)

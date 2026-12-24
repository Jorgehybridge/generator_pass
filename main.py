import sys
from generator.password_generator import generate_password


def main():

    if len(sys.argv) < 2:
        print("Uso: python main.py <longitud>")
        return

    try:
        length = int(sys.argv[1])
    except ValueError:
        print("Error: la longitud debe ser un número")
        return

    if length < 4:
        print("Error: la longitud mínima es 4")
        return

    password = generate_password(length)

    print("Contraseña generada:", password)


if __name__ == "__main__":
    main()
```[cite: 4]

### Qué debes verificar para que funcione
1. **Ubicación del archivo:** Guarda `main.py` en la **raíz** de la carpeta de tu proyecto.
2. **Importación requerida:** Como el código incluye `from generator.password_generator import generate_password`, asegúrate de tener una carpeta llamada `generator` y, dentro de ella, un archivo llamado `password_generator.py` con la función `generate_password` definida[cite: 4].
3. **Cómo probarlo:** Una vez que tengas ambos archivos listos, puedes ejecutarlo en tu terminal pasando la longitud deseada como argumento, por ejemplo:
   ```bash
   python main.py 12

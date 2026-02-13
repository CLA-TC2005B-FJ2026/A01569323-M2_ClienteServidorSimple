# Sistema Cliente-Servidor de Mensajería

Sistema simple de mensajería en tiempo real usando Python con sockets TCP. Permite la comunicación bidireccional entre un servidor y múltiples clientes.

## Descripción

Este proyecto contiene dos programas principales:

### `servidor.py`
Servidor TCP que:
- Escucha en el puerto 5555 (por defecto)
- Acepta múltiples conexiones simultáneas usando hilos (threads)
- Recibe mensajes de los clientes
- Envía confirmaciones de recepción
- Maneja desconexiones de forma segura

### `cliente.py`
Cliente TCP que:
- Se conecta al servidor especificado
- Envía mensajes de texto al servidor
- Recibe respuestas del servidor en tiempo real
- Permite desconexión mediante el comando "salir"

## Ejecutar en GitHub Codespaces

### Paso 1: Crear un Codespace
1. Ve a tu repositorio en GitHub
2. Haz clic en el botón **Code** (verde)
3. Selecciona la pestaña **Codespaces**
4. Haz clic en **Create codespace on main**

### Paso 2: Abrir dos terminales
Una vez en Codespaces:
1. Abre la terminal integrada (generalmente ya está abierta)
2. Divide la terminal en dos paneles:
   - Haz clic en el ícono de **split terminal** (se ve como dos rectángulos divididos)
   - O presiona `Ctrl + Shift + 5` (Windows/Linux) o `Cmd + \` (Mac)

### Paso 3: Ejecutar el servidor
En la **primera terminal**, ejecuta:
```bash
python3 servidor.py
```

Deberías ver:
```
[*] Servidor escuchando en 0.0.0.0:5555
[*] Esperando conexiones...
```

### Paso 4: Ejecutar el cliente
En la **segunda terminal**, ejecuta:
```bash
python3 cliente.py
```

Deberías ver:
```
[*] Conectando a localhost:5555...
[+] Conectado al servidor!
[*] Escribe 'salir' para desconectar

Bienvenido al servidor de mensajería!
Tú: 
```

### Paso 5: Enviar mensajes
1. Escribe un mensaje en la terminal del cliente y presiona Enter
2. El servidor recibirá el mensaje y enviará una confirmación
3. Puedes ver los mensajes en la terminal del servidor
4. Para desconectar, escribe `salir`

## Ejecutar en tu computadora local

### Requisitos
- Python 3.6 o superior

### Instalación
```bash
# Clonar el repositorio
git clone <url-de-tu-repositorio>
cd <nombre-del-repositorio>
```

### Ejecución
**Terminal 1 - Servidor:**
```bash
python3 servidor.py
```

**Terminal 2 - Cliente:**
```bash
python3 cliente.py
```

### Conectar a un servidor remoto
```bash
# Conectar a una IP específica
python3 cliente.py 192.168.1.100

# Conectar a una IP y puerto específico
python3 cliente.py 192.168.1.100 8080
```


## Personalización

### Cambiar el puerto del servidor
Edita `servidor.py` y modifica la llamada a `iniciar_servidor`:
```python
iniciar_servidor(host='0.0.0.0', puerto=8080)  # Usar puerto 8080
```

### Aumentar el tamaño del buffer
Modifica el valor en ambos archivos:
```python
mensaje = conexion.recv(4096).decode('utf-8')  # Buffer de 4KB
```

## Notas importantes

- En Codespaces, usa `localhost` o `127.0.0.1` para conectar el cliente al servidor
- El servidor acepta conexiones de cualquier IP (`0.0.0.0`)
- Los mensajes están limitados por el tamaño del buffer (1024 bytes por defecto)
- Para detener el servidor, presiona `Ctrl + C`

## Recursos adicionales

- [Documentación de sockets en Python](https://docs.python.org/3/library/socket.html)
- [Threading en Python](https://docs.python.org/3/library/threading.html)
- [GitHub Codespaces](https://github.com/features/codespaces)


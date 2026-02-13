#!/usr/bin/env python3
"""
Servidor de mensajería TCP simple
Escucha conexiones y permite comunicación bidireccional con clientes
"""

import socket
import threading

def manejar_cliente(conexion, direccion):
    """Maneja la comunicación con un cliente conectado"""
    print(f"[+] Cliente conectado desde {direccion}")
    
    try:
        # Enviar mensaje de bienvenida
        conexion.send("Bienvenido al servidor de mensajería!\n".encode('utf-8'))
        
        while True:
            # Recibir mensaje del cliente
            mensaje = conexion.recv(1024).decode('utf-8')
            
            if not mensaje or mensaje.lower().strip() == 'salir':
                print(f"[-] Cliente {direccion} se ha desconectado")
                break
            
            print(f"[{direccion}] {mensaje.strip()}")
            
            # Enviar confirmación al cliente
            respuesta = f"Servidor recibió: {mensaje}"
            conexion.send(respuesta.encode('utf-8'))
    
    except Exception as e:
        print(f"[!] Error con cliente {direccion}: {e}")
    
    finally:
        conexion.close()

def iniciar_servidor(host='0.0.0.0', puerto=5555):
    """Inicia el servidor y acepta conexiones"""
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        servidor.bind((host, puerto))
        servidor.listen(5)
        print(f"[*] Servidor escuchando en {host}:{puerto}")
        print("[*] Esperando conexiones...")
        
        while True:
            conexion, direccion = servidor.accept()
            # Crear un hilo para cada cliente
            hilo = threading.Thread(target=manejar_cliente, args=(conexion, direccion))
            hilo.start()
    
    except KeyboardInterrupt:
        print("\n[*] Servidor detenido por el usuario")
    except Exception as e:
        print(f"[!] Error en el servidor: {e}")
    finally:
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()

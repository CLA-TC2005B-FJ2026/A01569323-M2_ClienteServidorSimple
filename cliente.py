#!/usr/bin/env python3
"""
Cliente de mensajería TCP simple
Se conecta a un servidor y permite enviar mensajes de texto
"""

import socket
import threading
import sys

def recibir_mensajes(cliente):
    """Recibe mensajes del servidor en un hilo separado"""
    try:
        while True:
            mensaje = cliente.recv(1024).decode('utf-8')
            if not mensaje:
                print("\n[!] Conexión cerrada por el servidor")
                break
            print(f"\n{mensaje}")
            print("Tú: ", end="", flush=True)
    except Exception as e:
        print(f"\n[!] Error al recibir mensajes: {e}")

def conectar_servidor(host='localhost', puerto=5555):
    """Conecta al servidor y permite enviar mensajes"""
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"[*] Conectando a {host}:{puerto}...")
        cliente.connect((host, puerto))
        print("[+] Conectado al servidor!")
        print("[*] Escribe 'salir' para desconectar\n")
        
        # Iniciar hilo para recibir mensajes
        hilo_recibir = threading.Thread(target=recibir_mensajes, args=(cliente,))
        hilo_recibir.daemon = True
        hilo_recibir.start()
        
        # Enviar mensajes
        while True:
            mensaje = input("Tú: ")
            
            if mensaje.lower().strip() == 'salir':
                print("[*] Desconectando...")
                break
            
            cliente.send(mensaje.encode('utf-8'))
    
    except ConnectionRefusedError:
        print("[!] No se pudo conectar al servidor. Verifica que esté ejecutándose.")
    except KeyboardInterrupt:
        print("\n[*] Desconexión por el usuario")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        cliente.close()
        print("[*] Desconectado")

if __name__ == "__main__":
    # Permitir especificar host y puerto como argumentos
    host = sys.argv[1] if len(sys.argv) > 1 else 'localhost'
    puerto = int(sys.argv[2]) if len(sys.argv) > 2 else 5555
    
    conectar_servidor(host, puerto)

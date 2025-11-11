# cliente/cliente.py
import socket
import json
from PyQt5.QtCore import QThread, pyqtSignal
import parametros as p

# --- Funciones de Encriptación (Idénticas al servidor) ---
# Se asume que TAREA 7 se completa aquí también.
def encrypt(data_bytes, key):
    encrypted = bytearray()
    for i in range(len(data_bytes)):
        encrypted.append(data_bytes[i] ^ key[i % len(key)])
    return bytes(encrypted)

def decrypt(encrypted_bytes, key):
    decrypted = bytearray()
    for i in range(len(encrypted_bytes)):
        decrypted.append(encrypted_bytes[i] ^ key[i % len(key)])
    return bytes(decrypted)

# --- Hilo de Red ---

class ClientSocketThread(QThread):
    """
    Este hilo maneja la comunicación de red.
    Hereda de QThread para correr en paralelo a la GUI.
    """
    
    # TAREA 4: Definir las 3 señales necesarias
    # Pista: Una para el estado del juego (dict),
    # una para el ID del jugador (int),
    # y una para desconexión (sin argumentos).
    
    # game_state_received = pyqtSignal(...)
    # player_id_received = pyqtSignal(...)
    # connection_lost = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.is_running = True

    def run(self):
        """El corazón del hilo. Se conecta y escucha mensajes."""
        try:
            # TAREA 5: Conectarse al socket del servidor
            # TODO: self.client_socket.connect(...)
            print("Conectado al servidor.")
        except socket.error as e:
            print(f"No se pudo conectar: {e}")
            # self.connection_lost.emit() # Descomentar cuando la TAREA 4 esté lista
            return

        # Recibir el ID (se entrega listo)
        try:
            id_data = self.client_socket.recv(1024)
            decrypted_id_data = decrypt(id_data, p.XOR_KEY)
            id_message = json.loads(decrypted_id_data.decode('utf-8'))
            if id_message['type'] == 'assign_id':
                # self.player_id_received.emit(id_message['player_id']) # Descomentar
                pass # Borrar
        except Exception as e:
            print(f"Error recibiendo ID: {e}")
            # self.connection_lost.emit() # Descomentar
            return

        # Bucle principal de escucha
        while self.is_running:
            try:
                # TAREA 6: Implementar el protocolo de recepción
                # Pista 1: Recibir 4 bytes para el largo.
                # Pista 2: Convertir bytes a int: int.from_bytes(..., 'little')
                # Pista 3: Recibir el resto del mensaje (con un bucle si es necesario).
                # Pista 4: Desencriptar, decodificar (json) y EMITIR la señal.
                
                # message_len_bytes = ...
                # message_len = ...
                # data_buffer = ...
                # ... bucle while len(data_buffer) < message_len ...
                
                # decrypted_data = ...
                # game_state = ...
                # self.game_state_received.emit(game_state) # Descomentar
                
                pass # Borrar este pass

            except (socket.error, json.JSONDecodeError, UnicodeDecodeError):
                print("Conexión perdida con el servidor.")
                # self.connection_lost.emit() # Descomentar
                break
        
        self.client_socket.close()

    def send_message(self, message_dict):
        """Envía un mensaje (diccionario) al servidor."""
        try:
            # TAREA 8: Serializar, encriptar y enviar el mensaje
            # Pista: Los mensajes del cliente al servidor son simples
            # (no usan el protocolo de 4 bytes de largo).
            
            # message_json = ...
            # encrypted_message = ...
            # self.client_socket.sendall(...)
            pass # Borrar este pass
        except socket.error:
            pass
            
    def stop(self):
        self.is_running = False

# servidor/main.py
import socket
import threading
import time
import json
import parametros as p

# --- Lógica del Servidor ---

clients = []
game_state = {
    'ball': [p.WINDOW_WIDTH // 2, p.WINDOW_HEIGHT // 2],
    'ball_vel': [p.BALL_SPEED_X, p.BALL_SPEED_Y],
    'paddles': [p.WINDOW_HEIGHT // 2 - p.PADDLE_HEIGHT // 2] * 2,
    'score': [0, 0]
}


# --- Funciones de Encriptación ---

def encrypt(data_bytes, key):
    """Encripta bytes usando una clave XOR repetida."""
    # TAREA 7: Implementar encriptación XOR.
    # Pista: Es el mismo bucle que decrypt,
    # la operación XOR (^) es su propia inversa.
    encrypted = bytearray()
    # TODO: Escribe el bucle for
    # ...
    return bytes(encrypted)

def decrypt(encrypted_bytes, key):
    """Desencripta bytes usando una clave XOR repetida."""
    decrypted = bytearray()
    for i in range(len(encrypted_bytes)):
        decrypted.append(encrypted_bytes[i] ^ key[i % len(key)])
    return bytes(decrypted)

def update_game_state():
    global game_state
    game_state['ball'][0] += game_state['ball_vel'][0]
    game_state['ball'][1] += game_state['ball_vel'][1]
    ball_x, ball_y = game_state['ball']
    if ball_y <= 0 or ball_y >= p.WINDOW_HEIGHT - p.BALL_SIZE:
        game_state['ball_vel'][1] *= -1
    p1_y = game_state['paddles'][0]
    if (ball_x <= p.PADDLE_WIDTH and p1_y <= ball_y <= p1_y + p.PADDLE_HEIGHT):
        game_state['ball_vel'][0] *= -1
    p2_y = game_state['paddles'][1]
    if (ball_x >= p.WINDOW_WIDTH - p.PADDLE_WIDTH - p.BALL_SIZE and p2_y <= ball_y <= p2_y + p.PADDLE_HEIGHT):
        game_state['ball_vel'][0] *= -1
    if ball_x < 0:
        game_state['score'][1] += 1; reset_ball()
    elif ball_x > p.WINDOW_WIDTH:
        game_state['score'][0] += 1; reset_ball()

def reset_ball():
    game_state['ball'] = [p.WINDOW_WIDTH // 2, p.WINDOW_HEIGHT // 2]
    game_state['ball_vel'] = [p.BALL_SPEED_X, p.BALL_SPEED_Y]

def game_loop():
    while True:
        update_game_state()
        broadcast(game_state)
        time.sleep(1/10)

def broadcast(message):
    """Envía un mensaje a todos los clientes conectados."""
    message_json = json.dumps(message)
    message_bytes = message_json.encode('utf-8')
    
    # TAREA 8: Preparar y enviar el mensaje encriptado
    # Pista: Usar la función encrypt definida arriba
    # Pista 2: Sigue el protocolo: [4 bytes largo] + [data]
    
    # encrypted_message = ...
    # message_len = ... .to_bytes(4, 'little')
    
    for client_socket in clients:
        try:
            # TODO: Enviar el largo y el mensaje encriptado
            # client_socket.sendall(...)
            # client_socket.sendall(...)
            pass
        except socket.error:
            clients.remove(client_socket)

def handle_client(conn, player_id):
    """Maneja la conexión de un cliente específico."""
    print(f"Jugador {player_id + 1} conectado.")
    id_message = json.dumps({'type': 'assign_id', 'player_id': player_id})
    conn.sendall(encrypt(id_message.encode('utf-8'), p.XOR_KEY))

    while True:
        try:
            # TAREA 3: Recibir, desencriptar y decodificar el mensaje
            # Pista: El cliente envía mensajes simples (sin largo)
            data = conn.recv(1024)
            if not data:
                break
            
            # decrypted_data = ...
            # message = ...
            
            # Cuando decrypted_data y message estén listos, descomenta lo siguiente:
            # if message['type'] == 'move':
            #     game_state['paddles'][player_id] = message['y']
                
        except (socket.error, json.JSONDecodeError, UnicodeDecodeError):
            break
            
    print(f"Jugador {player_id + 1} desconectado.")
    if conn in clients:
        clients.remove(conn)
    conn.close()

def main():
    # TAREA 1: Crear, enlazar (bind) y escuchar (listen) el socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # TODO: server.bind(...)
    # TODO: server.listen()
    print(f"Servidor Pong escuchando en {p.HOST}:{p.PORT}")

    game_thread = threading.Thread(target=game_loop, daemon=True)
    game_thread.start()

    player_count = 0
    while player_count <= 2:
        # TAREA 2: Aceptar (accept) una nueva conexión
        # conn, addr = ...
        
        # clients.append(conn)
        
        # client_thread = threading.Thread(target=handle_client, args=(conn, player_count), daemon=True)
        # client_thread.start()
        
        # player_count += 1
        pass

if __name__ == "__main__":
    main()
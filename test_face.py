import cv2
import mediapipe as mp
import socket  
import json


UDP_IP = "127.0.0.1"
UDP_PORT = 5005
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh()
cap = cv2.VideoCapture(0)


while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(frame_rgb)

    if results.multi_face_landmarks:
        face = results.multi_face_landmarks[0]

        left_eye = face.landmark[33]
        right_eye = face.landmark[263]

        cx = (left_eye.x + right_eye.x) / 2 
        cy = (left_eye.y + right_eye.y) / 2

        print("Rostro detectado!")
        print("coordenada x:", cx)
        print("coordenada y:", cy)
        # data = {"face_detected": True, "center_x": cx, "center_y": cy}
        # sock.sendto(json.dumps(data).encode(), (UDP_IP, UDP_PORT))
        message = {"cx":cx,"cy":cy}   
        sock.sendto(json.dumps(message).encode(), (UDP_IP, UDP_PORT))

    cv2.imshow("Webcam", frame)
    
    if cv2.waitKey(1) & 0xFF == 27:  # Esc para salir
        break

cap.release()
cv2.destroyAllWindows()


# import socket
# import time

# UDP_IP = "127.0.0.1"
# UDP_PORT = 5005

# sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# while True:
#     message = '{"cx":0.5,"cy":0.5}'
#     sock.sendto(message.encode(), (UDP_IP, UDP_PORT))
#     print("enviado")
#     time.sleep(1)


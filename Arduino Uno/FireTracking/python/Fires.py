import cv2
import math
import time
import serial
import cvzone
from ultralytics import YOLO

# Initialize the webcam and Arduino connection
cap = cv2.VideoCapture(0)
# ArduinoSerial = serial.Serial('com8', 9600, timeout=0.1)
# time.sleep(0.5)
# out= cv2.VideoWriter('FaceByLight detection4.avi',fourcc,20.0,(640,480))

# Load the YOLO model
model = YOLO('../assets/Data/FireModel.pt')
print("Model loaded successfully")

# Define parameters
reset_time = 50
lX, lY = -1, -1
frame_counter = 0
classnames = ['fire']
width, height = 640, 480
limit_x, limit_y = int(width / 100 * 9), int(height / 100 * 9)

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    frame = cv2.resize(frame, (width, height))
    result = model(frame, stream=True)
    isDetection = False
    # Process the detection results
    for info in result:
        faces = info.boxes
        if frame_counter > reset_time:
            lX, lY = -1, -1
            frame_counter = 0
        for face in faces:
            confidence = math.ceil(face.conf[0] * 100)
            Class = int(face.cls[0])
            if confidence > 80:
                x, y, w, h = map(int, face.xyxy[0])
                xm, ym = (x + w) // 2, (y + h) // 2
                if (lX == -1 and lY == -1) or (xm - limit_x < lX < xm + limit_x) and (ym - limit_y < lY < ym + limit_y):
                    frame_counter = 0
                    lX, lY = xm, ym
                    position_str = f'X{xm}Y{ym}'
                    print("Position =", position_str)
                    # ArduinoSerial.write(position_str.encode('utf-8'))
                    cv2.rectangle(frame, (x, y), (w, h), (0, 0, 255), 2)
                    cvzone.putTextRect(frame, f'{classnames[Class]} {confidence}%', [x + 8, y + 100], scale=1.5,
                                       thickness=2)
                    isDetection = True
                else:
                    cv2.rectangle(frame, (x, y), (w, h), (255, 0, 0), 2)
                    cvzone.putTextRect(frame, f'{classnames[Class]} {confidence}%', [x + 8, y + 100], scale=1.5,
                                       thickness=2)
    if not isDetection:
        frame_counter += 1
    # Draw a central rectangle
    cv2.rectangle(frame, (width // 2 - 30, height // 2 - 30), (width // 2 + 30, height // 2 + 30), (255, 255, 255), 3)
    # Display the frame
    cv2.imshow('Fire Detection', frame)
    # Break the loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Release resources
cap.release()
cv2.destroyAllWindows()

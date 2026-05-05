from ultralytics import YOLO
import cv2
import torch
import serial
import time

if __name__ == '__main__':
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    fire_detector = YOLO('../assets/Data/yolov8-face.pt')

    camera = cv2.VideoCapture(0)
    camera.set(3, 640)
    camera.set(4, 480)
    width = 640
    height = 480
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    time.sleep(0.5)
    number_frames = 0
    frame_time = 40
    x_c = width // 100 * 10
    y_c = width // 100 * 8
    lfx, lfy = -1, -1
    while True:
        ret, img = camera.read()
        if not ret:
            break
        fires_results = fire_detector.predict(img, show=False, save=False, conf=0.7, stream=True, device=device)
        for fire_result in fires_results:
            cv2.rectangle(img, (width // 2 - 30, height // 2 - 30), (width // 2 + 30, height // 2 + 30),
                          (255, 255, 255), 3)
            fires = fire_result.boxes.xyxy
            confidences = fire_result.boxes.conf
            isFound = False
            for (x1, y1, x2, y2), confidence in zip(fires, confidences):
                x1, y1, x2, y2 = map(int, (x1, y1, x2, y2))
                if ((lfx == -1 or lfy == -1) or ((lfx - x_c <= (x2 + x1) // 2 <= lfx + x_c) and (
                        lfy - y_c <= (y2 + y1) // 2 <= lfy + y_c))) and not isFound:
                    number_frames = 0
                    isFound = True
                    lfx, lfy = (x2 + x1) // 2, (y2 + y1) // 2
                    confidence_percent = confidence * 100
                    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
                    cv2.putText(img, f"Locked:{confidence_percent:.2f}%", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                                0.9, (0, 0, 255), 2)
                elif number_frames >= frame_time and not isFound:
                    lfx, lfy = -1, -1
                    number_frames = 0
                else:
                    confidence_percent = confidence * 100
                    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(img, f"NonLocked:{confidence_percent:.2f}%", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                                0.9,
                                (0, 255, 0), 2)
                number_frames += 1
            if lfx >= 0 and lfy >= 0:
                cv2.circle(img, (lfx, lfy), 2, (255, 255, 255), 2)
        cv2.imshow("Face Recognition", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    camera.release()
    cv2.destroyAllWindows()

import cv2

def get_camera_index(max_devices=10):
    available = []

    for i in range(max_devices):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available.append(i)
            cap.release()
    return available

print ("利用可能なかめらID:", get_camera_index())

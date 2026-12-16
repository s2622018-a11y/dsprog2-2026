import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from pathlib import Path

model_path = str(Path(__file__).resolve().parent / "face_landmarker.task")


base_options = python.BaseOptions(model_asset_path=model_path)

# face landmarkerのオプションを設定
options = vision.FaceLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_faces=1
)

# カメラ映像を取り込む
cap = cv2.VideoCapture(0)
timestamp_ms = 0

with vision.FaceLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        h, w_, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        timestamp_ms += int(1000 / 30)  # 30fpsで処理する場合のタイムスタンプを更新
        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        if result.face_landmarks:
            landmarks = result.face_landmarks[0]
            # 468: 右目虹彩中心付近、473: 左目虹彩中心付近（映像の向きにより左右は反転して見える）
            rx, ry = int(landmarks[468].x * w_), int(landmarks[468].y * h)
            lx, ly = int(landmarks[473].x * w_), int(landmarks[473].y * h)

            # 目の中心に緑色の点を描画
            cv2.circle(frame, (rx, ry), 8, (0, 255, 0), -1)
            cv2.circle(frame, (lx, ly), 8, (0, 255, 0), -1)

            # 左上にx,yを表示する
            cv2.putText(
                frame,
                f"Right Eye: ({rx}, {ry})",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )
            cv2.putText(
                frame,
                f"Left Eye: ({lx}, {ly})",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Eye Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()

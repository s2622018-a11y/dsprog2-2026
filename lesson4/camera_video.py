import cv2
from pathlib import Path

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("カメラをひらけませんでした")
    exit()


width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    fps = 30.0

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
output_dir = Path(__file__).resolve().parent / "video"
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "output.mp4"

out = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
if not out.isOpened():
    print("動画ファイルを開けませんでした")
    cap.release()
    exit()

print(f"録画中: {output_path}")
print("終了するには 'q' キーを押してください")

while True:
    ret,frame = cap.read()

    if not ret:
        break

    out.write(frame)

    cv2.imshow("Recording", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
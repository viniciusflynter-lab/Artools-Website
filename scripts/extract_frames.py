import cv2
import os

video_path = 'assets/media/videos/video2.mp4'
output_dir = 'assets/frames'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame_count += 1
    # Save as webp for better performance, padded to 4 digits
    filename = os.path.join(output_dir, f"frame_{frame_count:04d}.webp")
    # OpenCV imwrite handles webp compression natively, quality from 0 to 100 (default is 100, we'll use 80)
    cv2.imwrite(filename, frame, [cv2.IMWRITE_WEBP_QUALITY, 80])

cap.release()
print(f"Extraction complete! Total frames: {frame_count}")

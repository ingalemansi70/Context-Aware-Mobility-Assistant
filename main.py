import cv2

from modules.ocr_module import read_and_speak
from modules.spatial_position import (
    get_position,
    get_distance_message
)
from modules.sign_meaning import get_sign_meaning
from modules.voice import speak_hindi

# Input image path
img_path = "test.jpg"

# Load input image
img = cv2.imread(img_path)

if img is None:
    print("Image not found! Please check test.jpg.")

else:
    # Get image dimensions
    h, w = img.shape[:2]
    print(f"Image size: {w}x{h}")

    # -------------------------
    # OCR TEST
    # -------------------------
    print("\n--- OCR TEST ---")

    text = read_and_speak(img)
    print(f"Final Output: {text}")

    # Retrieve contextual meaning of the detected sign
    meaning = get_sign_meaning(text)
    print(f"Meaning: {meaning}")
    print(f"Final Speak: Center me paas me board hai, {meaning}")

    # -------------------------
    # SPATIAL POSITION TEST
    # -------------------------
    print("\n--- SPATIAL POSITION TEST ---")

    # Demo bounding box coordinates (center region)
    x1 = int(w * 0.35)
    y1 = int(h * 0.35)
    x2 = int(w * 0.65)
    y2 = int(h * 0.85)

    # Calculate object center
    x_center = (x1 + x2) / 2

    # Calculate bounding box height
    box_height = y2 - y1

    # Get object position
    position = get_position(x_center, w)

    # Get approximate distance category
    distance = get_distance_message(box_height, h)

    print(f"Position: {position}")
    print(f"Distance: {distance}")

    # Generate final Hindi voice output
    meaning = get_sign_meaning(text)
    hindi_text = f"Saamne paas me board hai, {meaning}"
    print(f"Final Speak: {hindi_text}")
    speak_hindi(hindi_text)

print("\nAll tests completed!")
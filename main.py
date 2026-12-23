
import cv2
import pyttsx3
import threading
import queue
import time

from ocr.ocr_module import OCRModule
from spatial.spatial_module import SpatialModule

# Initialize modules
ocr = OCRModule()
spatial = SpatialModule()

# Voice output queue
voice_queue = queue.Queue()

def voice_worker():
    engine = pyttsx3.init()

    while True:
        message = voice_queue.get()

        if message is None:
            break

        engine.say(message)
        engine.runAndWait()
        voice_queue.task_done()

threading.Thread(
    target=voice_worker,
    daemon=True
).start()

# Open camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Camera not available")
    exit()

last_ocr_text = ""
last_ocr_time = 0

print("AI MOBILITY ASSISTANT STARTED")

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera frame error")
        break

    # Spatial detection
    spatial_results = spatial.detect_position(frame)

    # OCR detection
    ocr_results = ocr.detect_text(frame)

    # Terminal output
    print("\n--- SPATIAL POSITION ---")

    for item in spatial_results:
        print(
            f"{item['object']} -> {item['position']} "
            f"({item['confidence']}%)"
        )

    current_time = time.time()

    if ocr_results:
        print("\n--- OCR OUTPUT ---")

        for item in ocr_results:
            print(
                f"Text: {item['text']} | "
                f"Confidence: {item['confidence']}%"
            )

        # Announce recognized text without repeating it
        combined_text = ". ".join(
            item["text"] for item in ocr_results
        )

        if (combined_text != last_ocr_text or
                current_time - last_ocr_time > 10):

            voice_queue.put(combined_text)

            last_ocr_text = combined_text
            last_ocr_time = current_time

    # Display camera output
    cv2.imshow(
        "AI Mobility Assistant",
        frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

voice_queue.put(None)

print("AI Mobility Assistant stopped")

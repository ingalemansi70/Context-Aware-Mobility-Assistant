
import easyocr
import pyttsx3

# Initialize OCR reader for English text recognition
reader = easyocr.Reader(['en'])

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def read_and_speak(cropped_img):
    """
    Extracts text from the cropped image and
    converts the detected text to speech output.
    Returns the detected text as a string.
    """

    if cropped_img is None:
        return "Invalid image"

    try:
        results = reader.readtext(cropped_img)

        full_text = ""

        for bbox, text, prob in results:
            # Filter low-confidence detections to improve accuracy
            if prob > 0.5:
                full_text += text + " "

        full_text = full_text.strip()

        if full_text:
            print(f"Detected Text: {full_text}")

            engine.say(full_text)
            engine.runAndWait()

            return full_text

        else:
            print("No text found")
            return "No text found"

    except Exception as error:
        print(f"OCR Error: {error}")
        return "OCR processing failed"
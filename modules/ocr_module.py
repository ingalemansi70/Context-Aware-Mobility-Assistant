
import easyocr
import pyttsx3

# OCR Reader initialization
reader = easyocr.Reader(['en'])

# Text-to-Speech initialization
engine = pyttsx3.init()
engine.setProperty('rate', 150)


def read_and_speak(cropped_img):
    """
    Image se text read karta hai aur
    detected text ko voice mein convert karta hai.
    """

    if cropped_img is None:
        return "Invalid image"

    try:
        results = reader.readtext(cropped_img)

        full_text = ""

        for bbox, text, prob in results:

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

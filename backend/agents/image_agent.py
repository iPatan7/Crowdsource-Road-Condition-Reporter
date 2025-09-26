from PIL import Image
import io

def validate_and_process_image(file):
    try:
        image = Image.open(file)
        image.verify()  # Validate format
        # Reset file pointer after verify and ensure 3 channels (RGB)
        file.seek(0)
        image = Image.open(file).convert("RGB").resize((128, 128))
        return image
    except Exception as e:
        print("Invalid image:", e)
        return None

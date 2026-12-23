import cv2

def encode_image(frame):
    success, encoded_image = cv2.imencode(".jpg", frame)

    if not success:
        return None

    image_bytes = encoded_image.tobytes()

    return image_bytes
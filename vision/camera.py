import cv2
from vision import image_processing

def capture_image():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return {
            "success" : False,
            "output" : "I can't access the camera."
        }

    success, frame = camera.read()

    camera.release()

    if not success:
        return {
            "success" : False,
            "output" : "I could not capture frame."
        }

    image_bytes = image_processing.encode_image(frame)

    if image_bytes is None:
        return {
            "success" : False,
            "output" : "Image encoding failed"
        }
    
    return {
        "success" : True,
        "output" : image_bytes
    }

# use
# while True:
#     success, frame = camera.read()

#     if not success:
#         print("Error: Could not capture frame.")
#         break

#     cv2.imshow("Astro - Camera", frame)

#     key = cv2.waitKey(10)

#     if key == ord('s'):
#         cv2.imwrite("snapshot.jpg", frame)
#         print("Snapshot saved!")

#     if key == ord('q'):
#         break

# camera.release()
# cv2.destroyAllWindows()

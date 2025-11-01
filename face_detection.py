import cv2
import os

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

input_dir = 'sorted_images'

output_root_dir = 'cropped_faces'
os.makedirs(output_root_dir, exist_ok=True)

new_width = 50
new_height = 50

for folder in os.listdir(input_dir):
    input_folder = os.path.join(input_dir, folder)
    if not os.path.isdir(input_folder):
        continue

    output_dir = os.path.join(output_root_dir, folder)
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_folder):
        image_path = os.path.join(input_folder, filename)
        if not os.path.isfile(image_path):
            continue

        image = cv2.imread(image_path)
        if image is None:
            continue

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        for i, (x, y, w, h) in enumerate(faces):
            cropped_face = image[y:y+h, x:x+w]

            resized_face = cv2.resize(cropped_face, (new_width, new_height))

            output_path = os.path.join(output_dir, f'cropped_face_{filename}_{i}.jpg')
            cv2.imwrite(output_path, resized_face)

print('Face detection, cropping, and resizing completed.')

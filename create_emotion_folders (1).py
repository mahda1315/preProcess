import os
import csv
from PIL import Image


# Define the emotion labels and corresponding folder names
emotions = {
  0: "anger",
  1: "disgust",
  2: "fear",
  3: "happy",
  4: "sadness",
  5: "surprise",
  6: "contempt"
}


def create_folders(folder_path):
  """Creates folders for each emotion if they don't already exist."""
  for emotion in emotions.values():
    os.makedirs(os.path.join(folder_path, emotion), exist_ok=True)


def to_grayscale(image_data):
  """Converts a list of space-separated pixel values to a grayscale image."""
  # Split the data into a list of integers (assuming space separation)
  pixel_values = [int(pixel) for pixel in image_data.split()]
  width = int(len(pixel_values) ** 0.5)  # Assuming square images
  height = width

  # Create a grayscale image and set the pixel data
  grayscale_image = Image.new("L", (width, height))
  grayscale_image.putdata(pixel_values)
  return grayscale_image


def store_images(image_data, folder_path):
  """Stores images in subfolders based on emotion labels, converting to grayscale first."""
  with open(image_data, 'r') as csvfile:
    reader = csv.reader(csvfile)

    # Skip the header row
    next(reader)

    for row in reader:
      # Extract emotion label and pixel data
      emotion_label = int(row[0])
      image_data = row[1]

      # Get the folder name for the current emotion
      emotion_folder = emotions[emotion_label]

      # Convert image data to grayscale
      grayscale_image = to_grayscale(image_data)

      # Create the image filename
      image_filename = f"image_{len(os.listdir(os.path.join(folder_path, emotion_folder)))}.jpg"

      # Create the full path to the image file
      image_path = os.path.join(folder_path, emotion_folder, image_filename)

      # Save the grayscale image
      grayscale_image.save(image_path)


image_data = 'dataset.csv'
folder_path = 'sorted_images'

create_folders(folder_path)
store_images(image_data, folder_path)

print("Grayscale images stored in respective emotion folders!")
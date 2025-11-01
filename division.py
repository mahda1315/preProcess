import os
import random
import shutil

input_dir = 'cropped_faces'

train_dir = 'train_data'
test_dir = 'test_data'

os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

train_ratio = 0.8  # 80% for training, 20% for testing

for category_folder in os.listdir(input_dir):
    category_path = os.path.join(input_dir, category_folder)
    if not os.path.isdir(category_path):
        continue

    image_filenames = os.listdir(category_path)
    random.shuffle(image_filenames)

    num_train = int(len(image_filenames) * train_ratio)
    train_filenames = image_filenames[:num_train]
    test_filenames = image_filenames[num_train:]

    train_category_dir = os.path.join(train_dir, category_folder)
    os.makedirs(train_category_dir, exist_ok=True)
    for filename in train_filenames:
        src = os.path.join(category_path, filename)
        dst = os.path.join(train_category_dir, filename)
        shutil.copy(src, dst)

    test_category_dir = os.path.join(test_dir, category_folder)
    os.makedirs(test_category_dir, exist_ok=True)
    for filename in test_filenames:
        src = os.path.join(category_path, filename)
        dst = os.path.join(test_category_dir, filename)
        shutil.copy(src, dst)
print("Train-test split completed.")

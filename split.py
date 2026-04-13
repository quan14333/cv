import os
import random
import shutil

image_dir = "data/images"
label_dir = "data/labels"
output_dir = "data"

train_ratio = 0.8

for folder in ["images/train", "images/val", "labels/train", "labels/val"]:
    os.makedirs(os.path.join(output_dir, folder), exist_ok=True)

images = [f for f in os.listdir(image_dir) if f.lower().endswith((".jpg", ".png", ".jpeg"))]

random.shuffle(images)

split_index = int(len(images) * train_ratio)
train_images = images[:split_index]
val_images = images[split_index:]

def move_files(image_list, split):
    for img in image_list:
        label = img.rsplit(".", 1)[0] + ".txt"

        img_path = os.path.join(image_dir, img)
        label_path = os.path.join(label_dir, label)

        shutil.copy(img_path, os.path.join(output_dir, "images", split, img))

        if os.path.exists(label_path):
            shutil.copy(label_path, os.path.join(output_dir, "labels", split, label))
        else:
            print(f"Missing label: {img}")

move_files(train_images, "train")
move_files(val_images, "val")

print("DONE SPLIT!")
import os
import shutil
from pathlib import Path
import numpy as np

def polygon_to_bbox(polygon):
    """
    Convert polygon coordinates to bounding box.
    Polygon: [x1, y1, x2, y2, x3, y3, x4, y4]
    """
    xs = polygon[::2]
    ys = polygon[1::2]
    x_min = min(xs)
    x_max = max(xs)
    y_min = min(ys)
    y_max = max(ys)
    return x_min, y_min, x_max, y_max

def convert_labels_to_yolo(data_dir='data'):
    images_dir = Path(data_dir) / 'images'
    labels_dir = Path(data_dir) / 'labels'
    yolo_labels_dir = Path(data_dir) / 'yolo_labels'
    yolo_labels_dir.mkdir(exist_ok=True)

    for label_file in labels_dir.glob('*.txt'):
        image_file = images_dir / (label_file.stem + '.jpg')
        if not image_file.exists():
            continue

        # Assume labels are normalized (0-1)
        yolo_label_file = yolo_labels_dir / label_file.name
        with open(label_file, 'r') as f, open(yolo_label_file, 'w') as out_f:
            for line in f:
                parts = line.strip().split()
                if len(parts) != 9:
                    continue
                cls = int(parts[0])
                polygon = [float(p) for p in parts[1:]]
                x_min, y_min, x_max, y_max = polygon_to_bbox(polygon)
                x_center = (x_min + x_max) / 2
                y_center = (y_min + y_max) / 2
                width = x_max - x_min
                height = y_max - y_min
                out_f.write(f"{cls} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n")

def split_data(data_dir='data', train_ratio=0.8):
    images_dir = Path(data_dir) / 'images'
    yolo_labels_dir = Path(data_dir) / 'yolo_labels'
    train_images_dir = Path(data_dir) / 'train' / 'images'
    train_labels_dir = Path(data_dir) / 'train' / 'labels'
    val_images_dir = Path(data_dir) / 'val' / 'images'
    val_labels_dir = Path(data_dir) / 'val' / 'labels'

    for d in [train_images_dir, train_labels_dir, val_images_dir, val_labels_dir]:
        d.mkdir(parents=True, exist_ok=True)

    image_files = list(images_dir.glob('*.jpg'))
    np.random.shuffle(image_files)
    split_idx = int(len(image_files) * train_ratio)

    for img in image_files[:split_idx]:
        label = yolo_labels_dir / (img.stem + '.txt')
        shutil.copy(img, train_images_dir / img.name)
        if label.exists():
            shutil.copy(label, train_labels_dir / label.name)

    for img in image_files[split_idx:]:
        label = yolo_labels_dir / (img.stem + '.txt')
        shutil.copy(img, val_images_dir / img.name)
        if label.exists():
            shutil.copy(label, val_labels_dir / label.name)

if __name__ == '__main__':
    convert_labels_to_yolo()
    split_data()
    print("Data preprocessing completed.")

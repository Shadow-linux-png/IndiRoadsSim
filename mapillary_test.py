from ultralytics import YOLO
import os, csv, shutil

model = YOLO("pothole_detector.pt")

def process_local_images(image_dir, out_csv, pothole_images_dir, max_images=None):
    potholes = []
    img_files = [f for f in os.listdir(image_dir) if f.endswith(('.jpg', '.png', '.jpeg'))]
    if max_images:
        img_files = img_files[:max_images]
    total_images = len(img_files)
    processed = 0
    detected_images = 0
    os.makedirs(pothole_images_dir, exist_ok=True)
    try:
        for img_file in img_files:
            img_path = os.path.join(image_dir, img_file)
            try:
                results = model(img_path, conf=0.1)  # Lower confidence threshold for more detections
                detections = []
                for r in results:
                    for box in r.boxes.xyxy.cpu().numpy():  # use xyxy for coordinates
                        detections.append([box[0], box[1], box[2], box[3]])  # x1,y1,x2,y2
                if detections:  # If there are detections, copy the image
                    shutil.copy(img_path, os.path.join(pothole_images_dir, img_file))
                    potholes.extend(detections)
                    detected_images += 1
                processed += 1
                print(f"Processed {processed}/{total_images} images: {img_file} - Detections: {len(detections)}")
            except Exception as e:
                print(f"Error processing {img_file}: {e}")
                continue
    except KeyboardInterrupt:
        print("Processing interrupted. Saving partial results...")
    
    with open(out_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x1","y1","x2","y2"])
        writer.writerows(potholes)
    print(f"Potholes detected and saved in {out_csv}. Total detections: {len(potholes)}. Images with potholes: {detected_images} copied to {pothole_images_dir}")

if __name__ == "__main__":
    image_dir = "data/mapillary"
    pothole_images_dir = "data/pothole_images"
    os.makedirs("data", exist_ok=True)
    process_local_images(image_dir, "data/potholes_detected.csv", pothole_images_dir, max_images=None)

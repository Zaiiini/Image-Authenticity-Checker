# src/main.py

import os
import csv
from phash_checker import compare_with_reference
from exif_reader import extract_exif

# ===== Default directories =====
IMAGES_DIR = r"C:\Users\saad\OneDrive\Desktop\image_auth_checker\images"
REFERENCE_DIR = r"C:\Users\saad\OneDrive\Desktop\image_auth_checker\reference"
RESULTS_DIR = r"C:\Users\saad\OneDrive\Desktop\image_auth_checker\results"

# Create results folder if it doesn't exist
os.makedirs(RESULTS_DIR, exist_ok=True)
CSV_FILE_PATH = os.path.join(RESULTS_DIR, "results.csv")

def check_image(image_path, reference_dir):
    similarity = compare_with_reference(image_path, reference_dir)
    exif_data, missing_exif = extract_exif(image_path)
    
    # Decision logic
    if similarity > 85 or missing_exif:
        status = "Suspicious Image"
    else:
        status = "Likely Original"
    
    # Prepare result dictionary
    result = {
        "Image": os.path.basename(image_path),
        "pHash Similarity (%)": similarity,
        "Date Taken": exif_data.get("Date Taken"),
        "Device Model": exif_data.get("Device Model"),
        "Orientation": exif_data.get("Orientation"),
        "Modification Date": exif_data.get("Modification Date"),
        "Geolocation": exif_data.get("Geolocation"),
        "Status": status
    }
    
    # Print to console
    print(result)
    
    return result

def batch_check_images(images_dir, reference_dir, csv_file_path):
    """Check all images in a folder and save results to CSV."""
    results = []
    
    for img_file in os.listdir(images_dir):
        img_path = os.path.join(images_dir, img_file)
        
        # Skip non-image files
        if not img_file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            continue
        
        result = check_image(img_path, reference_dir)
        results.append(result)
    
    # Save to CSV
    with open(csv_file_path, mode='w', newline='', encoding='utf-8') as csv_file:
        fieldnames = ["Image", "pHash Similarity (%)", "Date Taken", "Device Model",
                      "Orientation", "Modification Date", "Geolocation", "Status"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"\nResults saved to: {csv_file_path}")

if __name__ == "__main__":
    batch_check_images(IMAGES_DIR, REFERENCE_DIR, CSV_FILE_PATH)

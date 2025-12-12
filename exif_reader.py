# src/exif_reader.py

import exifread

def extract_exif(image_path):
    """
    Extract key EXIF metadata from an image.
    Returns a dictionary and a boolean flag if any key EXIF is missing.
    """
    with open(image_path, 'rb') as f:
        tags = exifread.process_file(f, details=False)
    
    exif_data = {
        "Date Taken": tags.get("EXIF DateTimeOriginal", "Missing"),
        "Device Model": tags.get("Image Model", "Missing"),
        "Orientation": tags.get("Image Orientation", "Missing"),
        "Modification Date": tags.get("EXIF DateTimeDigitized", "Missing"),
        "Geolocation": "Available" if ("GPS GPSLatitude" in tags and "GPS GPSLongitude" in tags) else "Missing"
    }
    
    missing_exif = any(v == "Missing" for v in exif_data.values())
    return exif_data, missing_exif

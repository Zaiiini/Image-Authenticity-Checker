# src/phash_checker.py

from PIL import Image
import imagehash
import os

def compute_phash(image_path):
    """Compute the perceptual hash of an image."""
    image = Image.open(image_path)
    return imagehash.phash(image)

def compare_with_reference(image_path, reference_dir):
    """
    Compare an image with all images in the reference folder.
    Returns the highest similarity percentage.
    """
    image_hash = compute_phash(image_path)
    results = []
    
    for ref_image_name in os.listdir(reference_dir):
        ref_image_path = os.path.join(reference_dir, ref_image_name)
        
        # Skip non-image files
        if not ref_image_path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            continue
        
        ref_hash = compute_phash(ref_image_path)
        similarity = 100 - ((image_hash - ref_hash) * 100 / len(image_hash.hash) ** 2)
        results.append((ref_image_name, round(similarity, 2)))
    
    # Return highest similarity
    if results:
        best_match = max(results, key=lambda x: x[1])
        return best_match[1]  # highest similarity %
    else:
        return 0

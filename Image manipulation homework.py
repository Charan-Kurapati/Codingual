import os
import cv2
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_DIR = os.path.join(SCRIPT_DIR, "original_images")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "output_images")

os.makedirs(OUTPUT_DIR, exist_ok=True)

image_path = os.path.join(INPUT_DIR, "image.jpg")
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
else:
    print("Image loaded successfully!")

    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    plt.figure(figsize=(6, 6))
    plt.imshow(grayscale, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")
    plt.show()

    cv2.imwrite(os.path.join(OUTPUT_DIR, "grayscale.jpg"), grayscale)

    cropped = image[100:300, 200:400]

    plt.figure(figsize=(6, 6))
    plt.imshow(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))
    plt.title("Cropped Image")
    plt.axis("off")
    plt.show()

    cv2.imwrite(os.path.join(OUTPUT_DIR, "cropped.jpg"), cropped)

    height, width = image.shape[:2]

    centre = (width // 2, height // 2)

    rotation_matrix = cv2.getRotationMatrix2D(centre, 45, 1)

    rotated = cv2.warpAffine(image, rotation_matrix, (width, height))

    plt.figure(figsize=(6, 6))
    plt.imshow(cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB))
    plt.title("Rotated Image (45 Degrees)")
    plt.axis("off")
    plt.show()

    cv2.imwrite(os.path.join(OUTPUT_DIR, "rotated.jpg"), rotated)

    brightened = cv2.convertScaleAbs(image, alpha=1, beta=50)

    plt.figure(figsize=(6, 6))
    plt.imshow(cv2.cvtColor(brightened, cv2.COLOR_BGR2RGB))
    plt.title("Brightened Image")
    plt.axis("off")
    plt.show()

    cv2.imwrite(os.path.join(OUTPUT_DIR, "brightened.jpg"), brightened)

    print("\nAll transformed images have been saved!")
    print("Output folder:", OUTPUT_DIR)
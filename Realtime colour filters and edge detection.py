import cv2
import numpy as np


def apply_color_tint(image: np.ndarray, color: str) -> np.ndarray:
    """Return a copy of the BGR image showing only the requested color channel."""
    tinted = np.zeros_like(image)
    channel_map = {
        "b": 0,
        "g": 1, 
        "r": 2,
    }

    if color not in channel_map:
        raise ValueError(f"Unsupported tint color: '{color}'")

    channel_idx = channel_map[color]
    tinted[:, :, channel_idx] = image[:, :, channel_idx]
    return tinted


def apply_sobel(image: np.ndarray) -> np.ndarray:
    """Apply Sobel edge detection to the image."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    magnitude = cv2.magnitude(sobel_x, sobel_y)
    return cv2.convertScaleAbs(magnitude)


def apply_canny(image: np.ndarray, low_threshold: int = 100, high_threshold: int = 200) -> np.ndarray:
    """Apply Canny edge detection to the image."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return cv2.Canny(gray, low_threshold, high_threshold)


def main(image_path: str) -> None:
    original = cv2.imread(image_path)
    if original is None:
        raise FileNotFoundError(f"Could not load image at '{image_path}'.")

    window_name = "Interactive Image Filters"
    current_image = original.copy()

    print("Controls:")
    print("  'r' - Red tint")
    print("  'g' - Green tint")
    print("  'b' - Blue tint")
    print("  's' - Sobel edge detection")
    print("  'c' - Canny edge detection")
    print("  'q' - Quit")

    while True:
        cv2.imshow(window_name, current_image)
        key = cv2.waitKey(0) & 0xFF

        if key == 255:
            continue

        try:
            pressed = chr(key).lower()
            if pressed == "q":
                print("Exiting...")
                break
            elif pressed in ("r", "g", "b"):
                current_image = apply_color_tint(original, pressed)
            elif pressed == "s":
                current_image = apply_sobel(original)
            elif pressed == "c":
                current_image = apply_canny(original)
            else:
                raise KeyError(pressed)
        except (KeyError, ValueError):
            print(
                f"Invalid key pressed. Please use 'r', 'g', 'b' for tints, "
                f"'s' for Sobel, 'c' for Canny, or 'q' to quit."
            )

    cv2.destroyAllWindows()


if __name__ == "__main__":

    main("sample.jpg")

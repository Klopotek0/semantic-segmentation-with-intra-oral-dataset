import os
import numpy as np
from PIL import Image

def calculate_std_dev(directory):
    # Lista do przechowywania danych z wszystkich obrazów
    pixel_data = []

    # Wczytanie każdego obrazu z folderu
    for filename in os.listdir(directory):
        if filename.endswith('.png') or filename.endswith('.jpg'):  # Filtrujemy tylko pliki obrazów
            image_path = os.path.join(directory, filename)
            image = Image.open(image_path)
            image_array = np.array(image)

            # Konwersja do 2D, jeśli obraz jest w skali szarości
            if len(image_array.shape) == 2:
                image_array = image_array.reshape(-1, 1)

            pixel_data.append(image_array)

    # Konwersja listy do jednej wielkiej tablicy NumPy
    all_pixels = np.vstack(pixel_data)

    # Obliczenie odchylenia standardowego
    std_dev = np.std(all_pixels, axis=0)
    return std_dev

# Ścieżka do folderu z obrazami
folder_path = 'inzynierka dane/Vident-lab/data_robust/eval'
std_deviation = calculate_std_dev(folder_path)
print("Odchylenie standardowe pikseli:", std_deviation)

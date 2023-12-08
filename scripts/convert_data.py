import os
from PIL import Image
import numpy as np

def encode_mask(mask_path, output_path):
    mask = Image.open(mask_path).convert('L')  # Konwersja do skali szarości
    encoded_mask = np.where(np.array(mask) > 0, 1, 0)  # Zakodowanie: zęby jako 1, tło jako 0

    # Tworzenie palety kolorów (0: czarny, 1: biały)
    palette = [0, 0, 0, 255, 255, 255]  # RGB dla czarnego, następnie RGB dla białego

    # Przypisanie palety do maski
    encoded_mask_image = Image.fromarray(np.uint8(encoded_mask), 'P')  # 'P' dla obrazu paletowego
    encoded_mask_image.putpalette(palette)

    # Zapisanie maski
    encoded_mask_image.save(output_path)

# Folder z maskami
msk_dir = 'inzynierka dane/Vident-lab/4seq/seq_t11/masks'  # Zmień na odpowiednią ścieżkę

# Przetwarzanie każdej maski w folderze
for filename in os.listdir(msk_dir):
    if filename.endswith('.png') or filename.endswith('.jpg') or filename.endswith('.jpeg'):
        mask_path = os.path.join(msk_dir, filename)
        output_path = os.path.join(msk_dir, filename)
        encode_mask(mask_path, output_path)
        print(f'Zakodowano maskę: {filename}')

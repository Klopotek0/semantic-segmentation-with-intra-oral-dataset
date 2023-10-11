import numpy as np
import os
import matplotlib.pyplot as plt

root_folder = '4seq/seq_t11/GT'
file_name = '0120.npz'


full_path_to_npz = os.path.join(root_folder, file_name)


keys_of_interest = ['segmentation_masks', 'normal_map']

with np.load(full_path_to_npz) as data:

    available_keys = data.files
    print(f"Available arrays: {available_keys}")

    fig, axs = plt.subplots(len(keys_of_interest), figsize=(10, 8))

    for i, key in enumerate(keys_of_interest):
        if key in available_keys:
            array_data = data[key]

            if array_data.ndim == 1:  
                axs[i].plot(array_data)
            elif array_data.ndim == 2:  
                axs[i].imshow(array_data, cmap='gray')
            else:  # 3D array or higher
                axs[i].imshow(array_data[:, :, 0], cmap='gray') 

            axs[i].set_title(f"Plot of array with key: {key}")
        else:
            print(f"The key {key} was not found in the npz file.")

    plt.tight_layout()
    plt.show()

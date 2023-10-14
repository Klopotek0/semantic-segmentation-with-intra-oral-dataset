import os

# Define the paths
base_path = '/home/jakub/Desktop/inzynierka/inzynierka dane'
sub_folder1 = 'Vident-lab'
sub_folder2 = 'data_robust'
gt_folder = 'GT'
mask_folder = 'masks'

# Full path to the GT and masks folder
gt_path = os.path.join(base_path, sub_folder1, sub_folder2, gt_folder)
mask_path = os.path.join(base_path, sub_folder1, sub_folder2, mask_folder)

def rename_files_in_folder(folder_path, prefix):
    # List all files in the directory
    filenames = os.listdir(folder_path)
    
    # Sort them alphabetically (or numerically) to maintain current order
    filenames.sort()

    # First pass: Rename files to a temporary name
    for idx, filename in enumerate(filenames):
        temp_name = f"temp_{idx+1}.png"  # Temporary name
        os.rename(
            os.path.join(folder_path, filename),
            os.path.join(folder_path, temp_name)
        )

    # Second pass: Rename files to their final name
    temp_filenames = os.listdir(folder_path)
    temp_filenames.sort()
    
    for idx, temp_filename in enumerate(temp_filenames):
        new_name = f"{idx+1}.png"  # Final name
        os.rename(
            os.path.join(folder_path, temp_filename),
            os.path.join(folder_path, new_name)
        )

# Rename files in GT folder
rename_files_in_folder(gt_path, 'GT')

# Rename files in masks folder
rename_files_in_folder(mask_path, 'mask')

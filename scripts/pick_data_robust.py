import os
import shutil
import random

# Define source and destination paths
src_base_path = os.path.join('/home/jakub/Desktop/inzynierka/inzynierka dane','Vident-lab', 'data_MICCAI', 'train')
dest_base_path_images = '/home/jakub/Desktop/inzynierka/inzynierka dane/Vident-lab/data_robust/images'
dest_base_path_masks = '/home/jakub/Desktop/inzynierka/inzynierka dane/Vident-lab/data_robust/masks'

# Create destination folders if they don't exist
os.makedirs(dest_base_path_images, exist_ok=True)
os.makedirs(dest_base_path_masks, exist_ok=True)

# Iterate over each sequence folder in the source path
for sequence_folder in os.listdir(src_base_path):
    sequence_path = os.path.join(src_base_path, sequence_folder)

    # Path to GT and mask folders in the sequence
    gt_path = os.path.join(sequence_path, 'GT')
    mask_path = os.path.join(sequence_path, 'masks')

    # List files in GT and mask folders
    gt_files = os.listdir(gt_path)
    mask_files = os.listdir(mask_path)

    # Sort and shuffle the files
    #gt_files.sort()
    #mask_files.sort()

    gt_files = random.sample(gt_files, k=min(30, len(gt_files)))  # Select 20-30 random files
    mask_files = [file for file in mask_files if file in gt_files]  # Matching mask files

    # Copy selected GT and mask files to destination folders
    for gt_file, mask_file in zip(gt_files, mask_files):
        # Prepare source and destination paths for copying
        src_gt = os.path.join(gt_path, gt_file)
        src_mask = os.path.join(mask_path, mask_file)

        dest_gt = os.path.join(dest_base_path_images, f"{sequence_folder}_{gt_file}")
        dest_mask = os.path.join(dest_base_path_masks, f"{sequence_folder}_{mask_file}")

        # Perform the copy operation
        shutil.copy(src_gt, dest_gt)
        shutil.copy(src_mask, dest_mask)

print("Copying complete.")

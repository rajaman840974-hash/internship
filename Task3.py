import os
import shutil

# Step 1: Define source and destination folders
source_folder = "source_images"
destination_folder = "moved_images"

# Step 2: Create destination folder if not exists
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Step 3: Loop through files in source folder
for filename in os.listdir(source_folder):
    if filename.endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)
        
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")

print("✅ All .jpg files moved successfully!")
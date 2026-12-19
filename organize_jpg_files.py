import os
import shutil

def move_jpg_files(source_folder, destination_folder):
# 1. Check that the source folder exists
if not os.path.isdir(source_folder):
print(f"Error: source folder '{source_folder}' does not exist.")
return

# 2. Create the destination folder if it isn't there yet  
os.makedirs(destination_folder, exist_ok=True)  

moved_count = 0  

# 3. Go through every item in the source folder  
for filename in os.listdir(source_folder):  
    # Match .jpg in any case (photo.jpg, PHOTO.JPG, etc.)  
    if filename.lower().endswith(".jpg"):  
        source_path = os.path.join(source_folder, filename)  
        destination_path = os.path.join(destination_folder, filename)  

        # 4. Don't overwrite a file that already has the same name  
        if os.path.exists(destination_path):  
            name, ext = os.path.splitext(filename)  
            counter = 1  
            while os.path.exists(destination_path):  
                destination_path = os.path.join(  
                    destination_folder, f"{name}_{counter}{ext}"  
                )  
                counter += 1  

        # 5. Move the file  
        shutil.move(source_path, destination_path)  
        print(f"Moved: {filename}")  
        moved_count += 1  

print(f"\nDone! {moved_count} .jpg file(s) moved to '{destination_folder}'.")

if name == "main":
source = input("Enter the source folder path: ").strip()
destination = input("Enter the destination folder path: ").strip()
move_jpg_files(source, destination)

Right code for Task automation with python script project

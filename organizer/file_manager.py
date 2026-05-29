import os
import shutil


def organize_files(folder):

    moved_files = 0

    categories = {
        ".pdf": "PDF",
        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",
        ".docx": "Documents",
        ".txt": "Documents",
        ".mp4": "Videos"
    }

    for file in os.listdir(folder):

        file_path = os.path.join(folder, file)

        if os.path.isdir(file_path):
            continue

        extension = os.path.splitext(file)[1].lower()

        if extension in categories:

            target_folder = os.path.join(
                folder,
                categories[extension]
            )

            os.makedirs(target_folder, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(target_folder, file)
            )

            print(f"Moved: {file}")

            moved_files += 1

    return moved_files
import os
import shutil
from datetime import datetime


# 1. Locate the Downloads folder
downloads_path = os.path.join(
    os.path.expanduser("~"), "Downloads"
)

# 2. Create the history file path
history_path = os.path.join(downloads_path, "history.txt")


# 3. Define file categories and extensions
categories = {
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Installers": [".exe", ".msi"],
    "Archives": [".zip", ".rar", ".7z"]
}


# 4. Dry-run option
# True = Preview only
# False = Actually move files

DRY_RUN = False


# 5. Create category folders if they don't exist
for folder in categories:

    folder_path = os.path.join(downloads_path, folder)

    if not os.path.exists(folder_path):

        if not DRY_RUN:
            os.mkdir(folder_path)

        else:
            print("Would create folder:", folder)


# 6. Initialize file counters
counts = {folder: 0 for folder in categories}


# 7. Get all items from Downloads
files = os.listdir(downloads_path)


# 8. Check and organize each file
for file in files:

    file_path = os.path.join(downloads_path, file)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    # Skip history file
    if file == "history.txt":
        continue

    # Get file extension
    extension = os.path.splitext(file)[1].lower()

    # Find the matching category
    for folder, extensions in categories.items():

        if extension in extensions:

            destination_folder = os.path.join(
                downloads_path, folder
            )

            destination = os.path.join(
                destination_folder, file
            )

            # Prevent overwriting existing files
            if os.path.exists(destination):
                print("Skipped duplicate:", file)
                break

            if DRY_RUN:

                print("Would move:", file, "->", folder)

            else:

                # Move the file
                shutil.move(file_path, destination)

                # Get current date and time
                timestamp = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                # Record movement in history.txt
                with open(history_path, "a") as history:

                    history.write(
                        f"{timestamp} | {file} | Moved to {folder}\n"
                    )

                print("Moved:", file, "->", folder)

            counts[folder] += 1

            break


# 9. Display final summary
print("\n========== SUMMARY ==========")

for folder, count in counts.items():

    print(folder, ":", count, "files")


# 10. Display completion message
if DRY_RUN:

    print("\nPreview completed. No files were moved.")
    print("Set DRY_RUN = False to organize files.")

else:

    print("\nDownloads folder organized successfully!")
    print("Movement history saved in history.txt")
















    


   

















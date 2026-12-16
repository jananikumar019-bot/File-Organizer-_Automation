
import os
import shutil
import logging

# Create log file
logging.basicConfig(
    filename="file_organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# Get folder path from user
folder_path = input("Enter folder path: ")

try:
    if not os.path.exists(folder_path):
        print("Folder does not exist!")
    else:
        print("\n1. Organize Files")
        print("2. Rename a File")

        choice = input("Enter your choice: ")

        if choice == "1":

            for file in os.listdir(folder_path):

                file_path = os.path.join(folder_path, file)

                if os.path.isfile(file_path):

                    extension = os.path.splitext(file)[1]

                    if extension:
                        folder_name = extension[1:].upper()
                    else:
                        folder_name = "Others"

                    new_folder = os.path.join(
                        folder_path, folder_name
                    )

                    os.makedirs(new_folder, exist_ok=True)

                    destination = os.path.join(
                        new_folder, file
                    )

                    shutil.move(file_path, destination)

                    logging.info("Moved: " + file)
                    print(file, "moved to", folder_name)

            print("\nFiles organized successfully!")

        elif choice == "2":

            old_name = input("Enter old file name: ")
            new_name = input("Enter new file name: ")

            old_path = os.path.join(folder_path, old_name)
            new_path = os.path.join(folder_path, new_name)

            if os.path.isfile(old_path):

                if os.path.exists(new_path):
                    print("A file with this name already exists!")
                else:
                    os.rename(old_path, new_path)

                    logging.info(
                        "Renamed: " + old_name + " to " + new_name
                    )

                    print("File renamed successfully!")

            else:
                print("File not found!")

        else:
            print("Invalid choice!")

except Exception as e:
    logging.error(str(e))
    print("An error occurred:", e)

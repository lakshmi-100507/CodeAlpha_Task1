Task3_Automation.py

import os
import shutil

print("===== JPG FILE AUTOMATION =====")

source_folder = input("Enter source folder path: ")

destination_folder = input("Enter destination folder path: ")

if not os.path.isdir(source_folder):

    print("Source folder does not exist!")

else:

    os.makedirs(destination_folder, exist_ok=True)

    moved_count = 0

    for file_name in os.listdir(source_folder):

        if file_name.lower().endswith(".jpg"):

            source_path = os.path.join(
                source_folder, file_name
            )

            destination_path = os.path.join(
                destination_folder, file_name
            )

            if os.path.isfile(source_path):

                shutil.move(
                    source_path, destination_path
                )

                moved_count += 1

    print("Automation completed!")
    print("Total JPG files moved:", moved_count)

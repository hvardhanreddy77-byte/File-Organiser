import os
import shutil
from pathlib import Path

from file_category import (
    DocumentCategory,
    ImageCategory,
    VideoCategory,
    AudioCategory,
    ProgramCategory,
    ArchiveCategory,
    OtherCategory
)


class FileOrganizer:

    def __init__(self):

        # OtherCategory must be last because it matches every file.
        self.categories = [
            DocumentCategory(),
            ImageCategory(),
            VideoCategory(),
            AudioCategory(),
            ProgramCategory(),
            ArchiveCategory(),
            OtherCategory()
        ]

    def get_category(self, file_path):

        path = Path(file_path)

        for category in self.categories:
            if category.matches(path):
                return category

    def get_destination(self, file_path, category, reserved):

        folder = os.path.join(
            os.path.dirname(file_path),
            category.folder_name
        )

        

        filename = os.path.basename(file_path)
        destination = os.path.join(folder, filename)

        name, extension = os.path.splitext(filename)
        count = 1

        while os.path.exists(destination) or destination in reserved:

            new_name = f"{name}_{count}{extension}"
            destination = os.path.join(folder, new_name)
            count += 1

        reserved.add(destination)
        return destination

    def preview(self, files):

        print("\n========== ORGANIZATION PREVIEW ==========")

        if not files:
            print("No files found to organize.")
            return []

        plan = []
        reserved = set()

        for file_path in files:

            category = self.get_category(file_path)

            destination = self.get_destination(
                file_path, category, reserved
            )

            plan.append((file_path, destination))

            print(
                f"{os.path.basename(file_path)}"
                f"  -->  {category.folder_name}"
            )

        return plan

    def organize(self, plan):

        moved = 0

        print("\n========== ORGANIZING FILES ==========")

        for source, destination in plan:

            try:
                os.makedirs(os.path.dirname(destination), exist_ok=True)
                shutil.move(source, destination)
                print(f"Moved: {os.path.basename(source)}")
                moved += 1

            except (OSError, shutil.Error) as error:
                print(f"Could not move {source}: {error}")

        print("\nOrganization completed!")
        print("Files successfully moved:", moved)

        return moved
import os

from folder_manager import FolderManager
from file_scanner import FileScanner
from file_organizer import FileOrganizer


def main():

    print("=" * 45)
    print("       SMART FILE ORGANIZER")
    print("=" * 45)

    folder_manager = FolderManager()
    scanner = FileScanner()
    organizer = FileOrganizer()

    # Step 1: Select starting folder
    if not folder_manager.select_root_folder():
        return

    # Step 2: Select exact folder to organize
    selected_folder = folder_manager.select_folder()

    if selected_folder is None:
        print("Operation cancelled.")
        return

    # Prevent organizing the application's own source folder.
    project_folder = os.path.dirname(os.path.abspath(__file__))

    if os.path.normcase(os.path.abspath(selected_folder)) == os.path.normcase(project_folder):
        print("\nYou cannot organize the application's own project folder.")
        return

    print("\nSelected folder:", selected_folder)

    # Step 3: Scan files
    files = scanner.scan(selected_folder)

    if not files:
        print("\nNo files found in this folder.")
        return

    print("\nTotal files found:", len(files))

    # Step 4: Preview organization
    plan = organizer.preview(files)

    if not plan:
        return

    # Step 5: Ask for confirmation
    choice = input(
        "\nDo you want to organize these files? (yes/no): "
    ).strip().lower()

    if choice == "yes":
        organizer.organize(plan)
    else:
        print("\nOrganization cancelled. No files were moved.")


if __name__ == "__main__":
    main()
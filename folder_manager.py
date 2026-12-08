import os


class FolderManager:

    def __init__(self):
        self.root_folder = ""
        self.current_folder = ""

    def select_root_folder(self):
        while True:
            path = input("\nEnter the folder path: ").strip().strip('"')

            if os.path.isdir(path):
                self.root_folder = os.path.abspath(path)
                self.current_folder = self.root_folder
                return True

            print("Invalid folder path. Please try again.")

    def select_folder(self):

        while True:
            print("\n" + "=" * 45)
            print("CURRENT FOLDER:", self.current_folder)
            print("=" * 45)

            try:
                folders = [
                    name for name in os.listdir(self.current_folder)
                    if os.path.isdir(os.path.join(self.current_folder, name))
                ]
            except PermissionError:
                print("Permission denied.")
                return None

            print("\nSubfolders:")

            if folders:
                for i, folder in enumerate(folders, start=1):
                    print(f"{i}. {folder}")
            else:
                print("No subfolders found.")

            print("\n0. Select this folder")
            print("B. Go back")
            print("Q. Quit")

            choice = input("\nEnter your choice: ").strip().lower()

            if choice == "0":
                return self.current_folder

            elif choice == "b":
                if self.current_folder != self.root_folder:
                    self.current_folder = os.path.dirname(
                        self.current_folder
                    )
                else:
                    print("Already at the starting folder.")

            elif choice == "q":
                return None

            elif choice.isdigit() and 1 <= int(choice) <= len(folders):
                selected = folders[int(choice) - 1]
                self.current_folder = os.path.join(
                    self.current_folder, selected
                )

            else:
                print("Invalid choice.")
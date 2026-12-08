import os


class FileScanner:

    def scan(self, folder_path):

        files = []

        try:
            for name in os.listdir(folder_path):

                full_path = os.path.join(folder_path, name)

                if os.path.isfile(full_path):
                    files.append(full_path)

        except PermissionError:
            print("Permission denied while scanning the folder.")

        return files
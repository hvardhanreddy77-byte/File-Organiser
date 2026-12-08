from abc import ABC, abstractmethod


# Parent class
class FileCategory(ABC):

    @property
    @abstractmethod
    def folder_name(self):
        pass

    @property
    @abstractmethod
    def extensions(self):
        pass

    def matches(self, file_path):
        return file_path.suffix.lower() in self.extensions


# Child classes
class DocumentCategory(FileCategory):

    @property
    def folder_name(self):
        return "Documents"

    @property
    def extensions(self):
        return [".pdf", ".docx", ".txt", ".pptx"]


class ImageCategory(FileCategory):

    @property
    def folder_name(self):
        return "Images"

    @property
    def extensions(self):
        return [".jpg", ".jpeg", ".png", ".gif"]


class VideoCategory(FileCategory):

    @property
    def folder_name(self):
        return "Videos"

    @property
    def extensions(self):
        return [".mp4", ".mkv", ".avi"]


class AudioCategory(FileCategory):

    @property
    def folder_name(self):
        return "Audio"

    @property
    def extensions(self):
        return [".mp3", ".wav", ".flac"]


class ProgramCategory(FileCategory):

    @property
    def folder_name(self):
        return "Programs"

    @property
    def extensions(self):
        return [".py", ".c", ".cpp", ".java"]


class ArchiveCategory(FileCategory):

    @property
    def folder_name(self):
        return "Archives"

    @property
    def extensions(self):
        return [".zip", ".rar", ".7z"]


class OtherCategory(FileCategory):

    @property
    def folder_name(self):
        return "Others"

    @property
    def extensions(self):
        return []

    def matches(self, file_path):
        return True
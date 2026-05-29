from organizer.file_manager import organize_files
from config import DOWNLOADS_FOLDER


def main():

    moved_files = organize_files(DOWNLOADS_FOLDER)

    print()
    print("=" * 40)
    print(f"{moved_files} files organized successfully.")
    print("=" * 40)


if __name__ == "__main__":
    main()
"""
MOODIFY - Shared Validation and Error Handling
"""

import os
import string

# Input validation

def ask_yes_no(prompt):
    """Accept only Y or N."""

    while True:
        answer = input(prompt).strip().upper()

        if answer in ["Y", "N"]:
            return answer == "Y"

        print("\n✘ Invalid input! Please enter Y or N.")


def ask_choice(prompt, valid_choices):
    """Accept only the choices provided."""

    while True:
        choice = input(prompt).strip()

        if choice in valid_choices:
            return choice

        print("\n✘ Invalid choice! Please select a valid option.")


def ask_number(prompt, minimum, maximum):
    """Accept a whole number within the specified range."""

    while True:
        value = input(prompt).strip()

        if value.isdigit():
            number = int(value)

            if minimum <= number <= maximum:
                return number

        print(
            "\n✘ Invalid input! Please enter a number from "
            + str(minimum) + " to " + str(maximum) + "."
        )


def ask_text(label):
    """Reject empty text and commas."""

    while True:
        value = input("\nEnter " + label + ": ").strip()

        if value == "":
            print("\n✘ " + label.capitalize() + " cannot be empty!")

        elif "," in value:
            print("\n✘ Commas are not allowed!")

        else:
            return string.capwords(value)

# File error handling

def read_lines(file_path, missing_ok=False):
    """
    Read a text file safely.

    Returns:
        List of lines if successful.
        Empty list if the file is optional and missing.
        None if a file error occurs.
    """

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()

    except FileNotFoundError:

        if missing_ok:
            return []

        print("\n✘ File not found: " + os.path.basename(file_path))
        return None

    except OSError:
        print("\n✘ Unable to read: " + os.path.basename(file_path))
        return None


def write_lines(file_path, lines):
    """Write lines to a file safely."""

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.writelines(lines)

        return True

    except OSError:
        print("\n✘ Unable to save: " + os.path.basename(file_path))
        return False


def append_lines(file_path, lines):
    """Append lines to a file safely."""

    try:
        with open(file_path, "a", encoding="utf-8") as file:
            file.writelines(lines)

        return True

    except OSError:
        print("\n✘ Unable to save: " + os.path.basename(file_path))
        return False

def append_transaction(records):
    """
    Append records to multiple files.
    If an operation fails, restore the original files.
    """

    original_sizes = {}
    original_files = {}

    try:
        # Store original file information
        for file_path, lines in records:

            if not lines:
                continue

            if os.path.exists(file_path):
                original_files[file_path] = True
                original_sizes[file_path] = os.path.getsize(file_path)

            else:
                original_files[file_path] = False

        # Save all records
        for file_path, lines in records:

            if not lines:
                continue

            with open(file_path, "a", encoding="utf-8") as file:
                file.writelines(lines)

        return True

    except OSError:

        print("\n✘ Unable to save song information.")
        print("Attempting to restore the original files...")

        # Restore original files
        for file_path in original_files:

            try:

                if original_files[file_path]:

                    with open(file_path, "r+b") as file:
                        file.truncate(original_sizes[file_path])

                elif os.path.exists(file_path):

                    os.remove(file_path)

            except OSError:

                print(
                    "✘ Unable to restore:",
                    os.path.basename(file_path)
                )

        print("✘ Song was not completely saved.")
        return False

# UPDATE MULTIPLE FILES AS ONE TRANSACTION

def write_transaction(records):
    """
    Update multiple text files safely.
    If an operation fails, restore the original files.
    """

    original_files = {}

    try:

        # Store original file contents
        for file_path, lines in records:

            if os.path.exists(file_path):

                with open(file_path, "rb") as file:
                    original_files[file_path] = file.read()

            else:

                original_files[file_path] = None

        # Update all files
        for file_path, lines in records:

            with open(file_path, "w", encoding="utf-8") as file:
                file.writelines(lines)

        return True

    except OSError:

        print("\n✘ Unable to update song records.")
        print("Attempting to restore the original files...")

        # Restore original files
        for file_path, original_content in original_files.items():

            try:

                if original_content is None:

                    if os.path.exists(file_path):
                        os.remove(file_path)

                else:

                    with open(file_path, "wb") as file:
                        file.write(original_content)

            except OSError:

                print(
                    "✘ Unable to restore:",
                    os.path.basename(file_path)
                )

        print("✘ No further changes should be made until files are checked.")
        return False

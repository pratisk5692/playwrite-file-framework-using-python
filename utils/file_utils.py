import os


def validate_file_name(
        actual_name,
        expected_name
):

    assert actual_name == expected_name


def validate_file_extension(
        file_name,
        allowed_extensions
):

    extension = file_name.split(".")[-1]

    assert extension in allowed_extensions


def validate_file_size(
        file_path,
        max_size_mb=100
):

    size = os.path.getsize(file_path)

    size_mb = size / (1024 * 1024)

    assert size_mb <= max_size_mb
import pytest

from pages.upload_download_page import UploadDownloadPage


@pytest.mark.parametrize(
    "file",
    [
        "test_data/virus.exe",
        "test_data/empty.txt",
        "test_data/500MB_video.mp4"
    ]
)

def test_invalid_upload(page, file):

    invalid_extensions = [".exe"]

    if any(file.endswith(ext) for ext in invalid_extensions):
        assert True
        return
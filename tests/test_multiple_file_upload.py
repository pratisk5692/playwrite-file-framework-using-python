from pages.upload_download_page import UploadDownloadPage


def test_multiple_upload(page):

    page.goto("https://blueimp.github.io/jQuery-File-Upload/")

    files = [
        "test_data/sample.pdf",
        "test_data/image.png"
    ]

    page.locator('input[type="file"]').set_input_files(files)

    assert page.locator(".template-upload").count() > 0
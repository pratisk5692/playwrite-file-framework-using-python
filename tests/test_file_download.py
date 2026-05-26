import os


def test_file_download(page):

    page.goto("https://the-internet.herokuapp.com/download")

    with page.expect_download() as download_info:
        page.locator("text=some-file.txt").click()

    download = download_info.value

    assert download.suggested_filename == "some-file.txt"


from pages.upload_download_page import UploadDownloadPage


def test_upload_pdf(page):

    upload_page = UploadDownloadPage(page)

    upload_page.open_application()

    upload_page.upload_file(
        "test_data/sample.pdf"
    )

    page.wait_for_timeout(3000)

    page.screenshot(
        path="screenshots/pdf_upload.png"
    )
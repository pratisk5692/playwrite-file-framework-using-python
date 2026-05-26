class UploadDownloadPage:

    def __init__(self, page):

        self.page = page

        self.file_input = "#file-upload"

        self.download_button = "text=Download"

    def open_application(self):

        self.page.goto(
            "https://the-internet.herokuapp.com/upload"
        )

    def upload_file(self, file_path):

        self.page.locator(
            self.file_input
        ).set_input_files(file_path)

    def upload_multiple_files(self, files):

        self.page.locator(
            self.file_input
        ).set_input_files(files)

    def click_download(self):

        self.page.click(
            self.download_button
        )
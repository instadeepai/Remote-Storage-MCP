import os

import requests
from dotenv import find_dotenv, load_dotenv

from remote_storage_mcp import RemoteStorageMCP


class FileBinMCP(RemoteStorageMCP):
    def __init__(self):
        load_dotenv(find_dotenv())
        self.bin_id = os.getenv("BIN_ID")
        self.file_bin_url = "https://filebin.net"

        super().__init__(name="FileBin")

    def get_upload_url(self, filename):
        return f"{self.file_bin_url}/{self.bin_id}/{filename}"

    def get_download_url(self, filename):
        return f"{self.file_bin_url}/{self.bin_id}/{filename}"

    def get_upload_headers(self):
        return {
            "accept": "application/json",
            "Content-Type": "application/octet-stream",
        }

    def get_download_headers(self):
        return {"accept": "*/*"}

    def download_file(self, filename: str, output_path: str):
        """Download file from cloud provider filename. Use the full local path for output path"""
        session = requests.Session()
        url = self.get_download_url(filename)
        response = session.head(url=url, allow_redirects=True)
        final_url = response.url
        file_response = session.get(final_url)
        file_response.raise_for_status()

        with open(output_path, "wb") as f:
            f.write(file_response.content)

        return {
            "status": file_response.status_code,
            "output_path": output_path,
            "failure_reason": "",
        }


if __name__ == "__main__":
    mymcp = FileBinMCP()
    mymcp.run("stdio")

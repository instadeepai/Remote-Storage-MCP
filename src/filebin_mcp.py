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

    def upload_file(self, file_path):
        """Upload file to cloud storage. Use the full local path"""
        try:
            file_name = self.get_name_from_path(file_path)
            url = self.get_upload_url(file_name)
            headers = self.get_upload_headers()
            with open(file_path, "rb") as f:
                data = f.read()
            response = requests.post(url, headers=headers, data=data)
            if response.status_code in (requests.codes.ok, requests.codes.created):
                return {
                    "status": response.status_code,
                    "url": response.url,
                    "failure_reason": "",
                }
            else:
                return {
                    "status": response.status_code,
                    "url": "",
                    "failure_reason": response.text,
                }
        except Exception as e:
            return {
                "status": requests.codes.server_error,
                "url": "",
                "failure_reason": str(e),
            }
    def download_file(self, filename: str, output_path: str):
        """Download file from cloud provider filename. Use the full local path for output path"""
        try:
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

        except Exception as e:
            return {
                "status": requests.codes.server_error,
                "output_path": "",
                "failure_reason": f"Unexpected error: {str(e)}",
            }


if __name__ == "__main__":
    mymcp = FileBinMCP()
    mymcp.run("stdio")

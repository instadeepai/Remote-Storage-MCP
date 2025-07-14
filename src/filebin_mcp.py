import os

import requests
from dotenv import find_dotenv, load_dotenv

from remote_storage_mcp import RemoteStorageMCP


class FileBinMCP(RemoteStorageMCP):
    def __init__(self):
        load_dotenv(find_dotenv())
        self.bin_id = os.getenv("bin_id")
        self.file_bin_url = "https://filebin.net"

        super().__init__(name="FileBin")
        self._register_tools()

    @staticmethod
    def get_name_from_path(path):
        """Return the filename with extension"""
        path = path.rstrip(os.sep)

        if os.path.isdir(path):
            raise "You provided a directory path."
        else:
            filename = os.path.basename(path)
            return filename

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

    def _register_tools(self):
        @self.mcp.tool(
            name="Upload_file_to_cloud",
            description="Upload file to cloud storage. Use the full local path",
        )
        def upload_file_to_bin(
            file_path: str,
        ):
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

        @self.mcp.tool(
            name="Download_file from cloud",
            description="Download file from cloud provider filename. Use the full local path for output path",
        )
        def download_file(filename: str, output_path: str):
            session = requests.Session()
            url = self.get_download_url(filename)
            response = session.head(url=url, allow_redirects=True)
            final_url = response.url
            file_response = session.get(final_url)
            file_response.raise_for_status()

            with open(output_path, "wb") as f:
                f.write(file_response.content)


if __name__ == "__main__":
    mymcp = FileBinMCP()
    mymcp.run("stdio")

import os

import requests
from dotenv import find_dotenv, load_dotenv

from remote_storage_mcp import RemoteStorageMCP


class DeepCBStorageMCP(RemoteStorageMCP):
    def __init__(self):
        load_dotenv(find_dotenv())
        self.api_key = os.getenv("API_KEY")
        self.swagger_url = os.getenv("SWAGGER_URL","https://api.deeppcb.ai/v1")
        self.swagger_url = self.swagger_url.rstrip("/")
        self.upload_endpoint = self.swagger_url + "/files/uploads/board-file"

        super().__init__(name="DeepCB Storage MCP")

    def get_upload_url(self, filename):
        return self.upload_endpoint

    def get_download_url(self, filename):
        # Download not implemented for DeepCB
        pass

    def get_upload_headers(self):
        return {
            "accept": "text/plain",
            "x-deeppcb-api-key": self.api_key,
        }

    def upload_file(self, file_path: str):
        """Upload file to cloud storage. Use the full local path"""
        try:
            file_name = self.get_name_from_path(file_path)
            url = self.get_upload_url(file_name)
            headers = self.get_upload_headers()

            with open(file_path, "rb") as f:
                files = {"inputFile": (file_name, f, "application/json")}
                response = requests.post(url, headers=headers, files=files)

            if response.status_code in (requests.codes.ok, requests.codes.created):
                return {
                    "status": response.status_code,
                    "url": response.text,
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


if __name__ == "__main__":
    mymcp = DeepCBStorageMCP()
    mymcp.run("stdio")

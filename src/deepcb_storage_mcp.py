import os

import requests

from remote_storage_mcp import RemoteStorageMCP


class DeepCBStorageMCP(RemoteStorageMCP):
    def __init__(self):
        super().__init__(name="DeepCB Storage MCP")
        self.api_key = os.getenv("API_KEY")


    def get_upload_url(self, filename):
        return self.base_url+"/files/uploads/board-file"

    def get_upload_headers(self):
        return {
            "accept": "text/plain",
            "x-deeppcb-api-key": self.api_key,
        }
    def get_upload_payload(self, file_path: str):
        file_name = self.get_name_from_path(file_path)
        with open(file_path, "rb") as f:
            return {"files":{"inputFile": (file_name, f.read())}}
    def get_url_from_response(self, response):
        return response.text



if __name__ == "__main__":
    mymcp = DeepCBStorageMCP()
    mymcp.run("stdio")

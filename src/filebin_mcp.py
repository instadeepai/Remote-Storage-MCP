import os

from remote_storage_mcp import RemoteStorageMCP


class FileBinMCP(RemoteStorageMCP):
    def __init__(self):
        super().__init__(name="FileBin")

    def get_upload_url(self, filename):

        return os.path.join(self.base_url, os.getenv('BIN_ID'), filename)

    def get_upload_headers(self):
        return {
            "accept": "application/json",
            "Content-Type": "application/octet-stream",
        }
    def get_upload_payload(self, file_path: str):
        with open(file_path, "rb") as f:
            return {"data":f.read()}

            
    def get_url_from_response(self, response):
        return response.url


if __name__ == "__main__":
    mymcp = FileBinMCP()
    mymcp.run("stdio")




# Copyright 2022 InstaDeep Ltd. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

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

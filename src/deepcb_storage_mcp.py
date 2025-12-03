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


class DeepPCBStorageMCP(RemoteStorageMCP):
    def __init__(self):
        super().__init__(name="DeepPCB Storage MCP")
        self.api_key = os.getenv("API_KEY")


    def get_upload_url(self, filename):
        return os.path.join(self.base_url, "files/uploads/board-file")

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
    mymcp = DeepPCBStorageMCP()
    mymcp.run("stdio")

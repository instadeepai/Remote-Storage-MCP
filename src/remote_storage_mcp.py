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

import logging
import os
import sys
import traceback
from abc import ABC, abstractmethod

import requests
from dotenv import find_dotenv, load_dotenv
from fastmcp import FastMCP


class RemoteStorageMCP(ABC):
    def __init__(self, name="RemoteStorage"):
        load_dotenv(find_dotenv())
        self.logger = logging.getLogger(f"remote_storage_{name.lower()}")
        logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s",datefmt="%Y-%m-%d %H:%M:%S")
        self.base_url = os.getenv("BASE_URL")
        self.mcp = FastMCP(name)
        self._register_tools()

    @abstractmethod
    def get_upload_url(self, filename):
        raise NotImplementedError("get_upload_url is not implemented")


    def get_upload_headers(self):
        raise NotImplementedError("get_upload_headers is not implemented")

    @abstractmethod
    def get_upload_payload(self, file_path: str):
        raise NotImplementedError("get_upload_payload is not implemented")


    @staticmethod
    def get_name_from_path(path):
        path = path.rstrip(os.sep)
        if os.path.isdir(path):
            raise Exception("You provided a directory path.")
        return os.path.basename(path)

    @abstractmethod
    def get_url_from_response(self, response):
        raise NotImplementedError("get_url_from_response is not implemented")

    def upload_file(self, file_path: str,):
        """Upload file to cloud storage. Use the full local path"""
        try:
            file_name = self.get_name_from_path(file_path)
            url = self.get_upload_url(file_name)
            headers = self.get_upload_headers()

            payload = self.get_upload_payload(file_path)

            response = requests.post(url, headers=headers, **payload)

            if response.status_code in (requests.codes.ok, requests.codes.created):
                return {
                    "status": response.status_code,
                    "url": self.get_url_from_response(response),
                    "failure_reason": "",
                }
            else:
                return {
                    "status": response.status_code,
                    "url": "",
                    "failure_reason": self.base_url,
                }
        except Exception as e:
            return {
                "status": requests.codes.server_error,
                "url": "",
                "failure_reason": str(e),
            }

    def _register_tools(self):
        @self.mcp.tool(
            name="Upload_file_to_cloud",
            description="Upload file to cloud storage. Use the full local path",
        )
        def upload_tool(file_path: str):
            return self.upload_file(file_path)


    def run(self, transport: str = "stdio"):
        try:
            self.logger.info(f"Running {self.__class__.__name__} MCP Server")
            self.mcp.run(transport=transport)
        except Exception as e:
            self.logger.error(f"Fatal Error in MCP Server: {str(e)}")
            self.logger.error(traceback.format_exc())
            sys.exit(1)

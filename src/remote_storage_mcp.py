import logging
import os
import sys
import traceback
from abc import ABC, abstractmethod

import requests
from fastmcp import FastMCP


class RemoteStorageMCP(ABC):
    def __init__(self, name="RemoteStorage"):
        self.logger = logging.getLogger(f"remote_storage_{name.lower()}")
        self.logger.setLevel(logging.INFO)

        self.mcp = FastMCP(name)
        self._register_tools()

    @abstractmethod
    def get_upload_url(self, filename):
        pass

    @abstractmethod
    def get_download_url(self, filename):
        pass

    def get_upload_headers(self):
        return {}

    def get_download_headers(self):
        return {}

    @staticmethod
    def get_name_from_path(path):
        path = path.rstrip(os.sep)
        if os.path.isdir(path):
            raise Exception("You provided a directory path.")
        return os.path.basename(path)

    def upload_file_to_bin(self, file_path: str):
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

    def download_file(self, filename: str,output_path:str):
        """Download file from cloud provider filename."""
        pass

    def _register_tools(self):
        @self.mcp.tool(
            name="Upload_file_to_cloud",
            description="Upload file to cloud storage. Use the full local path",
        )
        def upload_tool(file_path: str):
            return self.upload_file_to_bin(file_path)

        @self.mcp.tool(
            name="Download_file_from_cloud",
            description="Download file from cloud provider filename into local output path",
        )
        def download_tool(filename: str,output_path: str):
            return self.download_file(filename,output_path)

    def run(self, transport: str = "stdio"):
        try:
            self.logger.info(f"Running {self.__class__.__name__} MCP Server")
            self.mcp.run(transport=transport)
        except Exception as e:
            self.logger.error(f"Fatal Error in MCP Server: {str(e)}")
            self.logger.error(traceback.format_exc())
            sys.exit(1)

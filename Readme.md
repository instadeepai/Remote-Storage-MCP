# FileBin MCP

## Overview

**What is FileBin MCP?** FileBin MCP is a Model Context Protocol (MCP) integration that enables seamless file
sharing and transfer through filebin.net. It provides a simple interface for uploading and downloading files
via natural language commands, making file sharing accessible directly from your AI assistant.

**How to use FileBin MCP**

1. Set up your filebin.net bin ID (you can create one at https://filebin.net/)
2. Configure your environment variables with your bin ID
3. Install the required dependencies (FastMCP, requests, python-dotenv)
4. Connect your MCP client to the FileBin MCP server
5. Start uploading and downloading files through natural language commands

## Features & Use Cases

### Seamless File Upload

-   **Upload Any File Type** Upload documents, images, code files, or any other file type to your shared
    filebin
-   **Automatic File Naming** Smart file naming based on the original file path, handling both files and
    directories
-   **Binary File Support** Full support for binary files with proper content-type handling

### Easy File Download

-   **Download by Filename** Retrieve files from your bin using just the filename
-   **Direct Content Access** Get file contents directly without needing to manage URLs or authentication

### Simple Integration

-   **Environment-Based Configuration** Easy setup using environment variables for bin management
-   **FastMCP Framework** Built on FastMCP for reliable and efficient MCP communication
-   **Error Handling** Comprehensive error reporting for failed uploads or downloads

## FAQ

**Q: Do I need to create a filebin account?** A: No, filebin.net allows anonymous bin creation. Simply visit
https://filebin.net/ to create a new bin and get your bin ID.

**Q: How long do files stay in the bin?** A: Files in filebin.net have a retention period which is a week when
developing this MCP. Check filebin.net's terms of service for specific retention policies changes.

**Q: Can I share files with others?** A: Yes! Once uploaded, files can be accessed by anyone with the bin ID
and filename, making it perfect for collaboration and file sharing.

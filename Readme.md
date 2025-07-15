# FileBin MCP

## Overview

**What is FileBin MCP?** FileBin MCP is a Model Context Protocol (MCP) integration that enables seamless file
sharing and transfer through filebin.net. It provides a simple interface for uploading and downloading files
via natural language commands, making file sharing accessible directly from your AI assistant.

## Installation
Make sure you have Python 3.10+, then install the required dependencies:

```bash
pip install fastmcp requests python-dotenv
```
## Configuration
1. Create a new bin at https://filebin.net. You'll be redirected to a unique bin ID.
2. Add your FileBin MCP server in your MCP client config:
```json
{
  "mcpServers": {
    "file_bin": {
      "command": "python path/to/filebin_mcp.py",
      "env": {
        "bin_id": "YOUR_BIN_ID"
      }
    }
  }
}
```
3. Start uploading and downloading files through natural language commands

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

## Tools

FileBin MCP provides the following tools:

### Upload_file_to_bin
Uploads a file to your filebin.net bin.

- **Parameters:**
  - `file_path`: Path to the file you want to upload (local file path)
- **Returns:**
  - `status`: HTTP status code
  - `url`: The upload URL used
  - `failure_reason`: Error message if upload fails (empty on success)

### Download_file from cloud
Download file from cloud provider filename. Use the full local path for output path.

- **Parameters:**
  - `filename`: Name of the file to download from the bin
  - `output_path`: Full local path where the downloaded file will be saved
- **Returns:**
  - Success message or exception

## FAQ

**Q: Do I need to create a filebin account?** A: No, filebin.net allows anonymous bin creation. Simply visit
https://filebin.net/ to create a new bin and get your bin ID.

**Q: How long do files stay in the bin?** A: Files in filebin.net have a retention period which is a week when
developing this MCP. Check filebin.net's terms of service for specific retention policies changes.

**Q: Can I share files with others?** A: Yes! Once uploaded, files can be accessed by anyone with the bin ID
and filename, making it perfect for collaboration and file sharing.

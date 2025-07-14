#!/bin/bash

if [[ -z "$1" || "$1" == "--setup" ]]; then
    if [[ "$1" == "--setup" ]]; then
        # Function to install Python3 and pip
        install_python() {
            echo "Python3 or pip not found. Installing..."

            if command -v apt-get >/dev/null 2>&1; then
                # Debian/Ubuntu
                sudo apt-get update
                sudo apt-get install -y python3 python3-pip
            elif command -v yum >/dev/null 2>&1; then
                # RedHat/CentOS
                sudo yum install -y python3 python3-pip
            else
                echo "Unsupported package manager. Please install Python3 and pip manually."
                exit 1
            fi
        }

        # Check if python3 is installed
        if ! command -v python3 >/dev/null 2>&1; then
            install_python
        else
            echo "Python3 is already installed."
        fi

        # Check if pip3 is installed
        if ! command -v pip3 >/dev/null 2>&1; then
            echo "pip3 not found. Installing pip..."
            if command -v python3 >/dev/null 2>&1; then
                curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
                python3 get-pip.py --user
                rm get-pip.py
                export PATH=$PATH:~/.local/bin
            else
                echo "Python3 is required to install pip3."
                exit 1
            fi
        else
            echo "pip3 is already installed."
        fi

        # Install required Python packages
        echo "Installing required Python packages..."
        pip3 install -r requirements.txt
    fi
    # Run the Python script
    echo "Starting the Python script..."
    python3 filebin_mcp.py
else
    echo "Usage: $0 [--setup]"
    echo "  --setup   Install dependencies and run the app."
    echo "  (no args) Just run the app."
    exit 1
fi

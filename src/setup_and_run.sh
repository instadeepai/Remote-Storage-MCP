#!/bin/bash

# Parse command line arguments
RUN_SETUP=false
SERVICE="filebin"  # Default service

for arg in "$@"; do
    case $arg in
        --setup)
            RUN_SETUP=true
            ;;
        --filebin)
            SERVICE="filebin"
            ;;
        --deeppcb)
            SERVICE="deeppcb"
            ;;
        *)
            echo "Usage: $0 [--setup] [--filebin|--deeppcb]"
            echo "  --setup           Install dependencies before running"
            echo "  --filebin         Run FileBin MCP (default)"
            echo "  --deeppcb          Run deeppcb Storage MCP"
            echo ""
            echo "Examples:"
            echo "  $0                          # Run filebin (default)"
            echo "  $0 --setup                  # Install deps and run filebin"
            echo "  $0 --deeppcb                 # Run deeppcb"
            echo "  $0 --setup --deeppcb         # Install deps and run deeppcb"
            exit 1
            ;;
    esac
done

# Run setup if requested
if [ "$RUN_SETUP" = true ]; then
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
    pip3 install -r ../requirements.txt
fi

# Run the selected service
echo "Starting $SERVICE MCP..."
if [ "$SERVICE" = "filebin" ]; then
    python3 filebin_mcp.py
elif [ "$SERVICE" = "deeppcb" ]; then
    python3 deeppcb_storage_mcp.py
fi

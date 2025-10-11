#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}Setting up Supply Chain Optimization Environment${NC}"

# Check if conda is installed
if ! command -v conda &> /dev/null
then
    echo -e "${YELLOW}Conda not found. Please install Miniconda or Anaconda first.${NC}"
    exit 1
fi

# Environment name
ENV_NAME="supply-chain-env"

# Remove existing environment if it exists
echo -e "${GREEN}Checking for existing environment...${NC}"
conda env list | grep -q "^${ENV_NAME} " && conda env remove -n ${ENV_NAME} -y

# Create new conda environment
echo -e "${GREEN}Creating conda environment: ${ENV_NAME}${NC}"
conda create -n ${ENV_NAME} python=3.10 -y

# Activate environment
echo -e "${GREEN}Activating environment...${NC}"
source $(conda info --base)/etc/profile.d/conda.sh
conda activate ${ENV_NAME}

# Upgrade pip
echo -e "${GREEN}Upgrading pip...${NC}"
pip install --upgrade pip

# Install requirements
if [ -f "requirements.txt" ]; then
    echo -e "${GREEN}Installing Python dependencies...${NC}"
    pip install -r requirements.txt
else
    echo -e "${YELLOW}requirements.txt not found. Skipping package installation.${NC}"
fi

echo -e "${GREEN}Environment setup complete!${NC}"
echo -e "${YELLOW}To activate the environment, run: conda activate ${ENV_NAME}${NC}"

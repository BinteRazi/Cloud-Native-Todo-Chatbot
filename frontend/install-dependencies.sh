#!/bin/bash

echo "Installing dependencies for the Todo Frontend Application..."
echo

cd frontend

if [ -d "node_modules" ]; then
    echo "Removing existing node_modules..."
    rm -rf node_modules
fi

echo "Installing dependencies..."
npm install

if [ $? -eq 0 ]; then
    echo
    echo "Installation completed successfully!"
    echo "You can now run the application with: npm run dev"
else
    echo
    echo "Installation failed. Please check your npm setup."
fi
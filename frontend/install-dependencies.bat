@echo off
echo Installing dependencies for the Todo Frontend Application...
echo.

cd frontend

if exist node_modules (
    echo Removing existing node_modules...
    rmdir /s /q node_modules
)

echo Installing dependencies...
npm install

if %ERRORLEVEL% == 0 (
    echo.
    echo Installation completed successfully!
    echo You can now run the application with: npm run dev
) else (
    echo.
    echo Installation failed. Please check your npm setup.
)

pause
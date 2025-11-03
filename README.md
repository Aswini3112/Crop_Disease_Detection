# Crop Disease Detection Website

## Status: ✅ RUNNING

The Flask application is successfully running at: **http://127.0.0.1:5000**

## Current Configuration

### Demo Mode
- The app is running in **demo mode** because PyTorch could not be installed due to insufficient disk space (~180 MB free, 619 MB needed)
- Predictions are **random** for demonstration purposes
- All other features (login, image upload, UI) are fully functional

### Login Credentials
- **Username:** `user`
- **Password:** `pass`

## Features Working
✅ Web interface accessible  
✅ Login system  
✅ Image upload  
✅ Disease detection (demo mode with random predictions)  
✅ Remedy suggestions  
✅ Logout functionality  

## To Enable Real ML Predictions

You need to:
1. **Free up disk space** (at least 700 MB)
2. Install PyTorch:
   ```powershell
   .\venv\Scripts\pip.exe install torch torchvision --index-url https://download.pytorch.org/whl/cpu
   ```
3. Train or download a proper model file (`crop_disease_model.pth`)

## Files
- `app.py` - Main Flask application (modified to work without PyTorch)
- `templates/` - HTML templates (index.html, login.html, detect.html)
- `static/uploads/` - Uploaded images storage
- `venv/` - Virtual environment

## How to Stop the Server
Press `Ctrl+C` in the terminal where the app is running, or kill the Python process.

## Notes
- The app automatically falls back to demo mode if PyTorch is not available
- Flash messages inform users when running in demo mode
- All 38 crop disease classes are supported in the remedies database

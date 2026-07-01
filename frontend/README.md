# Air Quality Index Predictor - Frontend

A modern, responsive web interface for the AQI Prediction API.

## Features

- ✨ Modern and intuitive user interface
- 📱 Fully responsive design (works on mobile, tablet, and desktop)
- 🎨 Beautiful gradient design with smooth animations
- 🔄 Real-time API health monitoring
- 📊 Visual AQI category indicators with color coding
- 🎯 Sample data filling for quick testing
- 💡 Input hints showing typical value ranges
- ⚡ Fast and lightweight (no external dependencies)

## Quick Start

### Option 1: Open Directly in Browser

1. Make sure the backend API is running:
   ```bash
   python app.py
   ```

2. Open `index.html` in your web browser:
   - Double-click `index.html`, or
   - Right-click and select "Open with" > Your browser

### Option 2: Run with Python HTTP Server

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Start a local server:
   ```bash
   # Python 3
   python -m http.server 8080
   
   # Or Python 2
   python -m SimpleHTTPServer 8080
   ```

3. Open in browser:
   ```
   http://localhost:8080
   ```

### Option 3: Run with Node.js HTTP Server

1. Install http-server globally (if not installed):
   ```bash
   npm install -g http-server
   ```

2. Navigate to frontend directory and run:
   ```bash
   cd frontend
   http-server -p 8080
   ```

3. Open in browser:
   ```
   http://localhost:8080
   ```

## Usage

1. **Check API Status**: The status bar at the top shows if the backend API is online

2. **Enter Values**: Fill in the air quality parameters
   - Use the "Fill Sample Data" button for quick testing
   - All fields accept decimal values
   - Hints show typical ranges for each parameter

3. **Select Model**: Choose which ML model to use for prediction

4. **Predict**: Click the "Predict AQI" button to get results

5. **View Results**: 
   - AQI value with color-coded category
   - Model used for prediction
   - Health advice based on AQI level

## AQI Categories

- **0-50**: Good (Green)
- **51-100**: Moderate (Yellow)
- **101-150**: Unhealthy for Sensitive Groups (Orange)
- **151-200**: Unhealthy (Red)
- **201-300**: Very Unhealthy (Purple)
- **301+**: Hazardous (Maroon)

## API Configuration

The frontend is configured to connect to:
```
http://localhost:8000
```

To change the API URL, edit the `API_BASE_URL` constant in `script.js`:

```javascript
const API_BASE_URL = 'http://your-api-url:port';
```

## File Structure

```
frontend/
├── index.html    # Main HTML structure
├── style.css     # Styling and animations
├── script.js     # JavaScript logic and API calls
└── README.md     # This file
```

## Browser Compatibility

- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Opera

## Troubleshooting

### API Connection Issues

If you see "Cannot connect to API":

1. Verify the backend is running:
   ```bash
   python app.py
   ```

2. Check the API URL in `script.js` matches your backend

3. If using a different port, update `API_BASE_URL`

### CORS Issues

If you encounter CORS errors, the backend already has CORS enabled. Make sure:
- Backend is running
- You're accessing from the correct domain/port

### Form Not Submitting

- Check browser console (F12) for JavaScript errors
- Ensure all required fields are filled
- Try the "Fill Sample Data" button to test

## Customization

### Change Color Theme

Edit the gradient colors in `style.css`:

```css
body {
    background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
}
```

### Add More Sample Data

Edit the `fillSampleData()` function in `script.js`.

## Support

For issues or questions:
- Check the backend logs
- Verify API is responding at `/health` endpoint
- Open browser console (F12) for error messages

## License

MIT License

# 🔥 Dataset Cleaner & Insights Generator

A professional web application for dataset analysis, cleaning suggestions, and visualization built with Gradio and Python.

## Features

- **Dataset Overview**: Shape, column types, and memory usage
- **Missing Value Analysis**: Comprehensive missing data detection
- **Smart Cleaning Suggestions**: Automated recommendations based on data patterns
- **Summary Statistics**: Detailed statistics for numeric and categorical columns
- **Interactive Visualizations**: Histograms and bar charts for data exploration
- **Error Handling**: Graceful handling of invalid files and edge cases

## Deployment on Hugging Face Spaces

### Quick Deploy

1. **Create a new Space** on [Hugging Face Spaces](https://huggingface.co/spaces)
2. **Choose Gradio** as the SDK
3. **Upload these files**:
   - `app.py`
   - `requirements.txt`
   - `README.md` (optional)
4. **Your app will automatically deploy!**

### Manual Setup

1. Clone this repository or create a new Space
2. Copy the `app.py` and `requirements.txt` files
3. Commit and push to your Space repository
4. The app will build and deploy automatically

### Configuration

The app works out-of-the-box with default settings. For custom configurations:

- Modify visualization parameters in `app.py`
- Adjust file size limits if needed
- Customize the UI theme in the Gradio Blocks configuration

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

The app will be available at `http://localhost:7860`

## Usage

1. Upload a CSV file using the file input
2. Explore the different tabs:
   - **Dataset Overview**: Basic information about your data
   - **Missing Value Analysis**: Identify data quality issues
   - **Cleaning Suggestions**: Get actionable recommendations
   - **Summary Statistics**: Understand your data distribution
   - **Visualizations**: Create plots for selected columns

## Technical Details

- **Backend**: Python with Pandas for data processing
- **Frontend**: Gradio for the web interface
- **Visualizations**: Matplotlib for charts and plots
- **Deployment**: Compatible with Hugging Face Spaces

## File Structure

```
├── app.py              # Main application code
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
# 🔥 Dataset Cleaner & Insights Generator

A professional web application for dataset analysis, cleaning suggestions, and visualization built with Python, Pandas, and Gradio.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Gradio](https://img.shields.io/badge/gradio-v4.0+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- **📊 Dataset Overview**: Shape, column types, and memory usage analysis
- **🔍 Missing Value Analysis**: Comprehensive missing data detection and visualization
- **🛠️ Smart Cleaning Suggestions**: Automated recommendations based on data patterns
- **📈 Summary Statistics**: Detailed statistics for numeric and categorical columns
- **📊 Interactive Visualizations**: Dynamic histograms and bar charts for data exploration
- **⚡ Error Handling**: Graceful handling of invalid files and edge cases
- **🎨 Clean UI**: Professional, tabbed interface for easy navigation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/dataset-cleaner.git
   cd dataset-cleaner
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://localhost:7860`

## 📖 Usage

1. **Upload CSV File**: Use the file input to upload your dataset
2. **Explore Analysis Tabs**:
   - **Dataset Overview**: Get basic information about your data structure
   - **Missing Value Analysis**: Identify data quality issues
   - **Cleaning Suggestions**: Receive actionable recommendations
   - **Summary Statistics**: Understand your data distribution
   - **Visualizations**: Create interactive plots for selected columns

## 🏗️ Project Structure

```
dataset-cleaner/
├── app.py              # Main application with DatasetAnalyzer class
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── sample_data/       # (Optional) Sample CSV files for testing
```

## 🔧 Technical Stack

- **Backend**: Python 3.8+
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Matplotlib
- **Web Interface**: Gradio
- **File Handling**: Built-in Python libraries

## 📊 Supported Data Types

- **Numeric**: Integer, Float, Decimal
- **Categorical**: String, Object, Category
- **Mixed**: Datasets with both numeric and categorical columns

## 🎯 Key Functionality

### Data Analysis
- Automatic data type detection
- Missing value percentage calculation
- Memory usage analysis
- Column-wise statistics

### Cleaning Recommendations
- **Low Missing (< 5%)**: Fill with mean/median/mode
- **Medium Missing (5-30%)**: Advanced imputation suggestions
- **High Missing (> 30%)**: Consider dropping recommendations

### Visualizations
- **Histograms**: For numeric columns with statistical overlays
- **Bar Charts**: For categorical columns with value counts
- **Dynamic Updates**: Real-time chart generation based on column selection

## 🚀 Deployment Options

### Local Development
```bash
python app.py
# Access at http://localhost:7860
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 7860
CMD ["python", "app.py"]
```

### Cloud Platforms
- **Heroku**: Deploy with Procfile
- **Railway**: Direct GitHub integration
- **Render**: Automatic deployments
- **Hugging Face Spaces**: Gradio-native platform

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Gradio](https://gradio.app/) for the web interface
- Data processing powered by [Pandas](https://pandas.pydata.org/)
- Visualizations created with [Matplotlib](https://matplotlib.org/)

## 📞 Support

If you encounter any issues or have questions:
- Open an [issue](https://github.com/yourusername/dataset-cleaner/issues)
- Check the [documentation](https://github.com/yourusername/dataset-cleaner/wiki)
- Review existing [discussions](https://github.com/yourusername/dataset-cleaner/discussions)
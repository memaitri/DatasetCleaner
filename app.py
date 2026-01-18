import gradio as gr
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import io
import base64
from typing import Tuple, Dict, Any, Optional

class DatasetAnalyzer:
    """Main class for dataset analysis and cleaning suggestions."""
    
    def __init__(self):
        self.df = None
        self.original_shape = None
    
    def load_dataset(self, file_path: str) -> Tuple[bool, str]:
        """Load and validate the uploaded CSV file."""
        try:
            self.df = pd.read_csv(file_path)
            self.original_shape = self.df.shape
            
            if self.df.empty:
                return False, "Error: The uploaded file is empty."
            
            return True, "Dataset loaded successfully!"
        
        except pd.errors.EmptyDataError:
            return False, "Error: The file is empty or contains no data."
        except pd.errors.ParserError:
            return False, "Error: Unable to parse the CSV file. Please check the format."
        except Exception as e:
            return False, f"Error loading file: {str(e)}"
    
    def get_dataset_overview(self) -> str:
        """Generate dataset overview information."""
        if self.df is None:
            return "No dataset loaded."
        
        overview = f"""
## Dataset Overview
- **Shape**: {self.df.shape[0]:,} rows × {self.df.shape[1]} columns
- **Memory Usage**: {self.df.memory_usage(deep=True).sum() / 1024**2:.2f} MB

### Column Information:
"""
        
        for col in self.df.columns:
            dtype = str(self.df[col].dtype)
            non_null = self.df[col].count()
            null_count = self.df[col].isnull().sum()
            
            overview += f"- **{col}** ({dtype}): {non_null:,} non-null, {null_count:,} missing\n"
        
        return overview
    
    def analyze_missing_values(self) -> str:
        """Analyze missing values and provide insights."""
        if self.df is None:
            return "No dataset loaded."
        
        missing_info = self.df.isnull().sum()
        missing_percent = (missing_info / len(self.df)) * 100
        
        analysis = "## Missing Value Analysis\n\n"
        
        if missing_info.sum() == 0:
            analysis += "✅ **Great news!** No missing values found in the dataset.\n"
            return analysis
        
        analysis += "### Missing Values Summary:\n"
        for col in missing_info.index:
            if missing_info[col] > 0:
                analysis += f"- **{col}**: {missing_info[col]:,} missing ({missing_percent[col]:.1f}%)\n"
        
        return analysis
    
    def generate_cleaning_suggestions(self) -> str:
        """Generate data cleaning suggestions based on missing values."""
        if self.df is None:
            return "No dataset loaded."
        
        missing_info = self.df.isnull().sum()
        missing_percent = (missing_info / len(self.df)) * 100
        
        suggestions = "## Cleaning Suggestions\n\n"
        
        if missing_info.sum() == 0:
            suggestions += "✅ **No cleaning needed** - Dataset has no missing values!\n"
            return suggestions
        
        # Categorize columns by missing value percentage
        low_missing = []  # < 5%
        medium_missing = []  # 5-30%
        high_missing = []  # > 30%
        
        for col in missing_info.index:
            if missing_info[col] > 0:
                pct = missing_percent[col]
                if pct < 5:
                    low_missing.append((col, pct, self.df[col].dtype))
                elif pct <= 30:
                    medium_missing.append((col, pct, self.df[col].dtype))
                else:
                    high_missing.append((col, pct, self.df[col].dtype))
        
        # Generate suggestions for each category
        if low_missing:
            suggestions += "### 🟢 Low Missing Values (< 5%) - Recommended to Fill:\n"
            for col, pct, dtype in low_missing:
                if pd.api.types.is_numeric_dtype(dtype):
                    suggestions += f"- **{col}** ({pct:.1f}%): Fill with median or mean\n"
                else:
                    suggestions += f"- **{col}** ({pct:.1f}%): Fill with mode or 'Unknown'\n"
        
        if medium_missing:
            suggestions += "\n### 🟡 Medium Missing Values (5-30%) - Consider Filling or Advanced Methods:\n"
            for col, pct, dtype in medium_missing:
                if pd.api.types.is_numeric_dtype(dtype):
                    suggestions += f"- **{col}** ({pct:.1f}%): Consider interpolation or predictive imputation\n"
                else:
                    suggestions += f"- **{col}** ({pct:.1f}%): Consider creating 'Missing' category or advanced imputation\n"
        
        if high_missing:
            suggestions += "\n### 🔴 High Missing Values (> 30%) - Consider Dropping:\n"
            for col, pct, dtype in high_missing:
                suggestions += f"- **{col}** ({pct:.1f}%): Consider dropping this column or investigate data collection issues\n"
        
        return suggestions
    
    def generate_summary_statistics(self) -> str:
        """Generate summary statistics for the dataset."""
        if self.df is None:
            return "No dataset loaded."
        
        stats = "## Summary Statistics\n\n"
        
        # Numeric columns
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            stats += "### Numeric Columns:\n"
            numeric_stats = self.df[numeric_cols].describe()
            
            for col in numeric_cols:
                stats += f"\n**{col}:**\n"
                stats += f"- Count: {numeric_stats.loc['count', col]:,.0f}\n"
                stats += f"- Mean: {numeric_stats.loc['mean', col]:.2f}\n"
                stats += f"- Std: {numeric_stats.loc['std', col]:.2f}\n"
                stats += f"- Min: {numeric_stats.loc['min', col]:.2f}\n"
                stats += f"- Max: {numeric_stats.loc['max', col]:.2f}\n"
        
        # Categorical columns
        categorical_cols = self.df.select_dtypes(include=['object', 'category']).columns
        if len(categorical_cols) > 0:
            stats += "\n### Categorical Columns:\n"
            
            for col in categorical_cols:
                unique_count = self.df[col].nunique()
                most_common = self.df[col].mode().iloc[0] if not self.df[col].mode().empty else "N/A"
                
                stats += f"\n**{col}:**\n"
                stats += f"- Unique values: {unique_count:,}\n"
                stats += f"- Most common: {most_common}\n"
                
                if unique_count <= 10:  # Show value counts for small categorical variables
                    value_counts = self.df[col].value_counts().head(5)
                    stats += "- Top values:\n"
                    for val, count in value_counts.items():
                        stats += f"  - {val}: {count:,}\n"
        
        return stats
    
    def get_column_options(self) -> Tuple[list, list]:
        """Get available columns for visualization."""
        if self.df is None:
            return [], []
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = self.df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        return numeric_cols, categorical_cols

def create_histogram(analyzer: DatasetAnalyzer, column: str) -> Optional[plt.Figure]:
    """Create histogram for numeric column."""
    if analyzer.df is None or column not in analyzer.df.columns:
        return None
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Remove missing values for plotting
    data = analyzer.df[column].dropna()
    
    if len(data) == 0:
        ax.text(0.5, 0.5, 'No data available for plotting', 
                ha='center', va='center', transform=ax.transAxes, fontsize=14)
        ax.set_title(f'Histogram: {column}')
        return fig
    
    ax.hist(data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    ax.set_title(f'Distribution of {column}', fontsize=14, fontweight='bold')
    ax.set_xlabel(column)
    ax.set_ylabel('Frequency')
    ax.grid(True, alpha=0.3)
    
    # Add statistics text
    stats_text = f'Count: {len(data):,}\nMean: {data.mean():.2f}\nStd: {data.std():.2f}'
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, 
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    plt.tight_layout()
    return fig

def create_bar_chart(analyzer: DatasetAnalyzer, column: str) -> Optional[plt.Figure]:
    """Create bar chart for categorical column."""
    if analyzer.df is None or column not in analyzer.df.columns:
        return None
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Get value counts (top 15 to avoid overcrowding)
    value_counts = analyzer.df[column].value_counts().head(15)
    
    if len(value_counts) == 0:
        ax.text(0.5, 0.5, 'No data available for plotting', 
                ha='center', va='center', transform=ax.transAxes, fontsize=14)
        ax.set_title(f'Bar Chart: {column}')
        return fig
    
    bars = ax.bar(range(len(value_counts)), value_counts.values, 
                  color='lightcoral', alpha=0.7, edgecolor='black')
    
    ax.set_title(f'Distribution of {column}', fontsize=14, fontweight='bold')
    ax.set_xlabel(column)
    ax.set_ylabel('Count')
    ax.set_xticks(range(len(value_counts)))
    ax.set_xticklabels(value_counts.index, rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar, value in zip(bars, value_counts.values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{value:,}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    return fig

# Initialize the analyzer
analyzer = DatasetAnalyzer()

def process_file(file):
    """Process uploaded file and return analysis results."""
    if file is None:
        return "Please upload a CSV file.", "", "", "", [], []
    
    # Load dataset
    success, message = analyzer.load_dataset(file.name)
    
    if not success:
        return message, "", "", "", [], []
    
    # Generate all analyses
    overview = analyzer.get_dataset_overview()
    missing_analysis = analyzer.analyze_missing_values()
    cleaning_suggestions = analyzer.generate_cleaning_suggestions()
    summary_stats = analyzer.generate_summary_statistics()
    
    # Get column options for dropdowns
    numeric_cols, categorical_cols = analyzer.get_column_options()
    
    return message, overview, missing_analysis, cleaning_suggestions, summary_stats, numeric_cols, categorical_cols

def update_histogram(column):
    """Update histogram based on selected column."""
    if not column:
        return None
    return create_histogram(analyzer, column)

def update_bar_chart(column):
    """Update bar chart based on selected column."""
    if not column:
        return None
    return create_bar_chart(analyzer, column)

# Create Gradio interface
with gr.Blocks(title="Dataset Cleaner & Insights Generator") as app:
    gr.Markdown("""
    # 🔥 Dataset Cleaner & Insights Generator
    
    Upload your CSV file to get comprehensive dataset analysis, cleaning suggestions, and visualizations.
    Perfect for data exploration and preprocessing!
    """)
    
    with gr.Row():
        file_input = gr.File(
            label="📁 Upload CSV File",
            file_types=[".csv"],
            type="filepath"
        )
    
    status_output = gr.Markdown(label="Status")
    
    with gr.Tabs():
        with gr.TabItem("📊 Dataset Overview"):
            overview_output = gr.Markdown()
        
        with gr.TabItem("🔍 Missing Value Analysis"):
            missing_output = gr.Markdown()
        
        with gr.TabItem("🛠️ Cleaning Suggestions"):
            cleaning_output = gr.Markdown()
        
        with gr.TabItem("📈 Summary Statistics"):
            stats_output = gr.Markdown()
        
        with gr.TabItem("📊 Visualizations"):
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Histogram (Numeric Columns)")
                    numeric_dropdown = gr.Dropdown(
                        label="Select Numeric Column",
                        choices=[],
                        interactive=True
                    )
                    histogram_plot = gr.Plot()
                
                with gr.Column():
                    gr.Markdown("### Bar Chart (Categorical Columns)")
                    categorical_dropdown = gr.Dropdown(
                        label="Select Categorical Column",
                        choices=[],
                        interactive=True
                    )
                    bar_chart_plot = gr.Plot()
    
    def update_dropdowns_and_process(file):
        """Process file and update dropdown choices."""
        if file is None:
            return "Please upload a CSV file.", "", "", "", [], [], gr.update(choices=[], value=None), gr.update(choices=[], value=None)
        
        # Load dataset
        success, message = analyzer.load_dataset(file.name)
        
        if not success:
            return message, "", "", "", [], [], gr.update(choices=[], value=None), gr.update(choices=[], value=None)
        
        # Generate all analyses
        overview = analyzer.get_dataset_overview()
        missing_analysis = analyzer.analyze_missing_values()
        cleaning_suggestions = analyzer.generate_cleaning_suggestions()
        summary_stats = analyzer.generate_summary_statistics()
        
        # Get column options for dropdowns
        numeric_cols, categorical_cols = analyzer.get_column_options()
        
        return (message, overview, missing_analysis, cleaning_suggestions, summary_stats, 
                numeric_cols, categorical_cols,
                gr.update(choices=numeric_cols, value=numeric_cols[0] if numeric_cols else None),
                gr.update(choices=categorical_cols, value=categorical_cols[0] if categorical_cols else None))

    # Event handlers
    file_input.change(
        fn=update_dropdowns_and_process,
        inputs=[file_input],
        outputs=[
            status_output,
            overview_output,
            missing_output,
            cleaning_output,
            stats_output,
            numeric_dropdown,
            categorical_dropdown,
            numeric_dropdown,
            categorical_dropdown
        ]
    )
    
    numeric_dropdown.change(
        fn=update_histogram,
        inputs=[numeric_dropdown],
        outputs=[histogram_plot]
    )
    
    categorical_dropdown.change(
        fn=update_bar_chart,
        inputs=[categorical_dropdown],
        outputs=[bar_chart_plot]
    )

if __name__ == "__main__":
    app.launch(theme=gr.themes.Soft())
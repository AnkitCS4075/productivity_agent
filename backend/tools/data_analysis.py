"""
Data Analysis tool - Read and analyze Excel/CSV files
"""

import pandas as pd
import os
import json

class DataAnalysisTool:
    def __init__(self):
        self.data_dir = "data/analysis"
        os.makedirs(self.data_dir, exist_ok=True)
    
    def read_data(self, file_path):
        """Read Excel or CSV file and return data preview"""
        try:
            if not os.path.exists(file_path):
                return {"success": False, "error": "File not found"}
            
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.xlsx') or file_path.endswith('.xls'):
                df = pd.read_excel(file_path)
            else:
                return {"success": False, "error": "Unsupported file format"}
            
            # Get basic statistics
            return {
                "success": True,
                "file_path": file_path,
                "rows": len(df),
                "columns": list(df.columns),
                "dtypes": df.dtypes.to_dict(),
                "preview": df.head(5).to_dict(orient='records'),
                "shape": df.shape,
                "null_counts": df.isnull().sum().to_dict()
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def analyze(self, file_path, analysis_type, parameters):
        """Perform analysis on data - aggregations, pivots, charts, etc."""
        try:
            if not os.path.exists(file_path):
                return {"success": False, "error": "File not found"}
            
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.xlsx') or file_path.endswith('.xls'):
                df = pd.read_excel(file_path)
            else:
                return {"success": False, "error": "Unsupported file format"}
            
            if analysis_type == "aggregate":
                return self._aggregate(df, parameters)
            elif analysis_type == "pivot":
                return self._pivot(df, parameters)
            elif analysis_type == "chart":
                return self._chart_data(df, parameters)
            elif analysis_type == "clean":
                return self._clean_data(df, parameters)
            elif analysis_type == "stats":
                return self._compute_stats(df, parameters)
            else:
                return {"success": False, "error": f"Unknown analysis type: {analysis_type}"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _aggregate(self, df, parameters):
        """Perform aggregation"""
        try:
            group_by = parameters.get("group_by", [])
            agg_func = parameters.get("agg_func", "sum")
            agg_column = parameters.get("agg_column")
            
            if not group_by or not agg_column:
                return {"success": False, "error": "group_by and agg_column required"}
            
            result = df.groupby(group_by)[agg_column].agg(agg_func).reset_index()
            
            return {
                "success": True,
                "analysis_type": "aggregate",
                "result": result.to_dict(orient='records'),
                "message": f"Aggregated by {group_by}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _pivot(self, df, parameters):
        """Perform pivot table analysis"""
        try:
            index = parameters.get("index")
            columns = parameters.get("columns")
            values = parameters.get("values")
            agg_func = parameters.get("agg_func", "sum")
            
            if not index or not columns or not values:
                return {"success": False, "error": "index, columns, and values required"}
            
            pivot_result = df.pivot_table(index=index, columns=columns, values=values, aggfunc=agg_func)
            
            return {
                "success": True,
                "analysis_type": "pivot",
                "result": pivot_result.to_dict(),
                "message": f"Pivot table created"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _chart_data(self, df, parameters):
        """Prepare data for chart visualization"""
        try:
            chart_type = parameters.get("type", "bar")
            x_col = parameters.get("x_column")
            y_col = parameters.get("y_column")
            
            if not x_col or not y_col:
                return {"success": False, "error": "x_column and y_column required"}
            
            chart_data = df[[x_col, y_col]].to_dict(orient='records')
            
            return {
                "success": True,
                "analysis_type": "chart",
                "chart_type": chart_type,
                "data": chart_data,
                "message": f"Chart data prepared ({chart_type})"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _clean_data(self, df, parameters):
        """Clean messy tabular data"""
        try:
            # Remove null values
            df_clean = df.dropna()
            
            # Remove duplicates
            df_clean = df_clean.drop_duplicates()
            
            # Trim whitespace from string columns
            for col in df_clean.select_dtypes(include=['object']).columns:
                df_clean[col] = df_clean[col].str.strip()
            
            return {
                "success": True,
                "analysis_type": "clean",
                "original_rows": len(df),
                "cleaned_rows": len(df_clean),
                "removed_nulls": len(df) - len(df_clean),
                "preview": df_clean.head(5).to_dict(orient='records'),
                "message": f"Data cleaned: removed {len(df) - len(df_clean)} rows"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _compute_stats(self, df, parameters):
        """Compute descriptive statistics"""
        try:
            numeric_cols = df.select_dtypes(include=['number']).columns
            
            stats = {}
            for col in numeric_cols:
                stats[col] = {
                    "mean": float(df[col].mean()),
                    "median": float(df[col].median()),
                    "std": float(df[col].std()),
                    "min": float(df[col].min()),
                    "max": float(df[col].max())
                }
            
            return {
                "success": True,
                "analysis_type": "stats",
                "statistics": stats,
                "message": "Descriptive statistics computed"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def write_results(self, input_file, output_file, data):
        """Write analysis results back to Excel file"""
        try:
            # Read original file
            if input_file.endswith('.csv'):
                df = pd.read_csv(input_file)
            elif input_file.endswith('.xlsx') or input_file.endswith('.xls'):
                df = pd.read_excel(input_file)
            else:
                return {"success": False, "error": "Unsupported file format"}
            
            # Create DataFrame from results
            if isinstance(data, list):
                results_df = pd.DataFrame(data)
            else:
                results_df = pd.DataFrame([data])
            
            # Write to Excel with multiple sheets
            with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Original Data', index=False)
                results_df.to_excel(writer, sheet_name='Analysis Results', index=False)
            
            return {
                "success": True,
                "output_file": output_file,
                "message": f"Results written to {output_file}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

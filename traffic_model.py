"""
Traffic Model - Machine Learning Regression Project
Created: April 13, 2026
Purpose: Predict vehicle speed based on traffic patterns
Version: 1.0
"""

import pandas as pd
import numpy as np
import pickle
import argparse
from datetime import datetime, timedelta
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import os

class TrafficModel:
    """
    Traffic prediction model using machine learning regression
    Created: April 13, 2026
    """
    
    def __init__(self, data_path="traffic_data.csv", model_path="traffic_model.pkl"):
        self.data_path = data_path
        self.model_path = model_path
        self.model = None
        self.scaler = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.df = None
        self.creation_date = "2026-04-13"
        
    def generate_sample_data(self, num_samples=500, save=True):
        """
        Generate sample traffic dataset
        Columns: time, vehicles, speed
        Date Generated: Current Date/Time
        """
        print(f"\n{'='*60}")
        print(f"Generating Sample Traffic Data")
        print(f"Generation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Number of Samples: {num_samples}")
        print(f"{'='*60}")
        
        np.random.seed(42)
        
        # Generate time data (hours of day)
        times = np.random.randint(0, 24, num_samples)
        
        # Generate vehicle count (correlation with time)
        vehicles = 50 + times * 5 + np.random.normal(0, 20, num_samples)
        vehicles = np.clip(vehicles, 0, 500).astype(int)
        
        # Generate speed (inverse correlation with vehicles)
        speed = 100 - (vehicles / 5) + np.random.normal(0, 5, num_samples)
        speed = np.clip(speed, 10, 120)
        
        # Create DataFrame
        self.df = pd.DataFrame({
            'time': times,
            'vehicles': vehicles,
            'speed': speed
        })
        
        print(f"✓ Dataset created with shape: {self.df.shape}")
        print(f"\nFirst 5 rows:")
        print(self.df.head())
        print(f"\nDataset Statistics:")
        print(self.df.describe())
        
        # Save to CSV
        if save:
            self.df.to_csv(self.data_path, index=False)
            print(f"\n✓ Dataset saved to: {self.data_path}")
            print(f"  File size: {os.path.getsize(self.data_path)} bytes")
            print(f"  Generation timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return self.df
    
    def load_data(self):
        """
        Load traffic data from CSV
        """
        print(f"\nLoading data from: {self.data_path}")
        
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"✓ Data loaded successfully")
            print(f"  Rows: {len(self.df)}")
            print(f"  Columns: {list(self.df.columns)}")
            print(f"  File timestamp: {datetime.fromtimestamp(os.path.getmtime(self.data_path)).strftime('%Y-%m-%d %H:%M:%S')}")
            return self.df
        
        except FileNotFoundError:
            print(f"✗ File not found: {self.data_path}")
            return None
    
    def prepare_data(self, test_size=0.2):
        """
        Prepare data for model training
        - Split into training and testing sets
        - Apply feature scaling
        """
        print(f"\n{'='*60}")
        print(f"Data Preparation")
        print(f"{'='*60}")
        
        if self.df is None:
            print("✗ No data loaded. Load data first.")
            return False
        
        # Separate features and target
        X = self.df[['time', 'vehicles']]
        y = self.df['speed']
        
        print(f"Features shape: {X.shape}")
        print(f"Target shape: {y.shape}")
        
        # Split data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        print(f"\n✓ Train-Test Split (test_size={test_size}):")
        print(f"  Training set: {self.X_train.shape[0]} samples ({(1-test_size)*100:.1f}%)")
        print(f"  Testing set: {self.X_test.shape[0]} samples ({test_size*100:.1f}%)")
        
        # Feature scaling
        self.scaler = StandardScaler()
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)
        
        print(f"\n✓ Feature Scaling Applied (StandardScaler)")
        print(f"  Train mean: {self.X_train.mean(axis=0)}")
        print(f"  Train std: {self.X_train.std(axis=0)}")
        
        return True
    
    def train_model(self, model_type='random_forest'):
        """
        Train regression model
        Supported models: linear_regression, random_forest
        Training date: Current Date/Time
        """
        print(f"\n{'='*60}")
        print(f"Model Training - {model_type.upper()}")
        print(f"Training Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")
        
        if self.X_train is None:
            print("✗ Data not prepared. Prepare data first.")
            return False
        
        try:
            if model_type == 'linear_regression':
                self.model = LinearRegression()
                print("Using: Linear Regression")
            elif model_type == 'random_forest':
                self.model = RandomForestRegressor(
                    n_estimators=100,
                    max_depth=10,
                    random_state=42,
                    n_jobs=-1
                )
                print("Using: Random Forest Regressor")
                print("  Parameters: n_estimators=100, max_depth=10")
            else:
                print(f"✗ Unknown model type: {model_type}")
                return False
            
            # Train model
            self.model.fit(self.X_train, self.y_train)
            print(f"\n✓ Model trained successfully")
            print(f"Training Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            return True
        
        except Exception as e:
            print(f"✗ Training failed: {str(e)}")
            return False
    
    def evaluate_model(self):
        """
        Evaluate model accuracy on training and testing sets
        """
        print(f"\n{'='*60}")
        print(f"Model Evaluation")
        print(f"Evaluation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")
        
        if self.model is None:
            print("✗ Model not trained. Train model first.")
            return False
        
        # Training set predictions
        y_train_pred = self.model.predict(self.X_train)
        train_mse = mean_squared_error(self.y_train, y_train_pred)
        train_mae = mean_absolute_error(self.y_train, y_train_pred)
        train_r2 = r2_score(self.y_train, y_train_pred)
        
        # Testing set predictions
        y_test_pred = self.model.predict(self.X_test)
        test_mse = mean_squared_error(self.y_test, y_test_pred)
        test_mae = mean_absolute_error(self.y_test, y_test_pred)
        test_r2 = r2_score(self.y_test, y_test_pred)
        
        # Print results
        print("\n📊 TRAINING SET METRICS:")
        print(f"  Mean Squared Error (MSE): {train_mse:.4f}")
        print(f"  Mean Absolute Error (MAE): {train_mae:.4f}")
        print(f"  R² Score: {train_r2:.4f} ({train_r2*100:.2f}%)")
        
        print("\n📊 TESTING SET METRICS:")
        print(f"  Mean Squared Error (MSE): {test_mse:.4f}")
        print(f"  Mean Absolute Error (MAE): {test_mae:.4f}")
        print(f"  R² Score: {test_r2:.4f} ({test_r2*100:.2f}%)")
        
        print("\n📈 MODEL ACCURACY:")
        print(f"  Training Accuracy: {train_r2*100:.2f}%")
        print(f"  Testing Accuracy: {test_r2*100:.2f}%")
        
        # Check for overfitting
        diff = abs(train_r2 - test_r2)
        if diff > 0.1:
            print(f"\n⚠️  Warning: Potential overfitting detected (diff: {diff:.4f})")
        else:
            print(f"\n✓ Good model generalization (diff: {diff:.4f})")
        
        return {
            'train_r2': train_r2,
            'test_r2': test_r2,
            'train_mae': train_mae,
            'test_mae': test_mae
        }
    
    def predict(self, time, vehicles):
        """
        Make prediction for given inputs
        """
        if self.model is None or self.scaler is None:
            print("✗ Model not trained or scaler not available")
            return None
        
        # Scale input
        input_data = np.array([[time, vehicles]])
        input_scaled = self.scaler.transform(input_data)
        
        # Predict
        prediction = self.model.predict(input_scaled)[0]
        return prediction
    
    def show_sample_predictions(self, num_samples=10):
        """
        Show sample predictions from test set
        Display format: time, vehicles, actual_speed, predicted_speed, error
        """
        print(f"\n{'='*60}")
        print(f"Sample Predictions from Test Set")
        print(f"Number of Samples: {num_samples}")
        print(f"{'='*60}\n")
        
        if self.model is None:
            print("✗ Model not trained")
            return
        
        # Get predictions
        y_test_pred = self.model.predict(self.X_test)
        
        # Display samples
        print(f"{'Time':<6} {'Vehicles':<10} {'Actual':<10} {'Predicted':<12} {'Error':<10}")
        print("-" * 60)
        
        for i in range(min(num_samples, len(self.X_test))):
            # Get original values
            time_val = self.df.loc[self.X_test.index[i], 'time'] if hasattr(self.X_test, 'index') else i
            vehicles_val = self.df.loc[self.X_test.index[i], 'vehicles'] if hasattr(self.X_test, 'index') else i
            actual = self.y_test.iloc[i] if isinstance(self.y_test, pd.Series) else self.y_test[i]
            predicted = y_test_pred[i]
            error = abs(actual - predicted)
            
            print(f"{int(time_val):<6} {int(vehicles_val):<10} {actual:<10.2f} {predicted:<12.2f} {error:<10.2f}")
        
        print("-" * 60)
    
    def save_model(self):
        """
        Save trained model using pickle
        Save date: Current Date/Time
        """
        if self.model is None:
            print("✗ No model to save. Train model first.")
            return False
        
        try:
            model_data = {
                'model': self.model,
                'scaler': self.scaler,
                'created_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'model_type': type(self.model).__name__
            }
            
            with open(self.model_path, 'wb') as f:
                pickle.dump(model_data, f)
            
            print(f"\n✓ Model saved successfully")
            print(f"  File: {self.model_path}")
            print(f"  File size: {os.path.getsize(self.model_path)} bytes")
            print(f"  Model type: {model_data['model_type']}")
            print(f"  Saved at: {model_data['created_date']}")
            return True
        
        except Exception as e:
            print(f"✗ Failed to save model: {str(e)}")
            return False
    
    def load_model(self):
        """
        Load trained model from pickle file
        """
        try:
            with open(self.model_path, 'rb') as f:
                model_data = pickle.load(f)
            
            self.model = model_data['model']
            self.scaler = model_data['scaler']
            
            print(f"\n✓ Model loaded successfully")
            print(f"  File: {self.model_path}")
            print(f"  Model type: {model_data['model_type']}")
            print(f"  Created: {model_data['created_date']}")
            return True
        
        except FileNotFoundError:
            print(f"✗ Model file not found: {self.model_path}")
            return False


def main():
    """
    Main function with command-line argument handling
    Created: April 13, 2026
    """
    parser = argparse.ArgumentParser(
        description='Traffic Model - ML Regression Project (Created: April 13, 2026)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python traffic_model.py --generate-data --samples 500
  python traffic_model.py --data --save-model
  python traffic_model.py --generate-data --samples 1000 --save-model
        '''
    )
    
    parser.add_argument('--generate-data', action='store_true',
                      help='Generate sample traffic data')
    parser.add_argument('--samples', type=int, default=500,
                      help='Number of samples to generate (default: 500)')
    parser.add_argument('--data', action='store_true',
                      help='Load and process existing data')
    parser.add_argument('--save-model', action='store_true',
                      help='Train and save model')
    
    args = parser.parse_args()
    
    # Create model instance
    model = TrafficModel()
    
    print("\n" + "="*60)
    print("  TRAFFIC MODEL - MACHINE LEARNING REGRESSION")
    print("="*60)
    print(f"Project Created: April 13, 2026")
    print(f"Execution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    # Generate data if requested
    if args.generate_data or args.data:
        if args.generate_data:
            model.generate_sample_data(num_samples=args.samples, save=True)
        else:
            model.load_data()
        
        # Prepare data
        if model.df is not None:
            model.prepare_data()
            
            # Train model
            if args.save_model:
                model.train_model(model_type='random_forest')
                model.evaluate_model()
                model.show_sample_predictions(num_samples=15)
                model.save_model()
            else:
                model.train_model(model_type='linear_regression')
                model.evaluate_model()
                model.show_sample_predictions(num_samples=10)
    else:
        print("\nUsage examples:")
        print("  --generate-data        Generate sample dataset")
        print("  --samples NUM          Number of samples (default: 500)")
        print("  --data                 Load existing data")
        print("  --save-model           Train and save model with pickle")
        print("\nRun with --help for more information")
    
    print("\n" + "="*60)
    print(f"Execution Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()

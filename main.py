from config.settings import THRESHOLDS
from data.data_loader import load_data
from data.preprocessor import normalize, standardize
from models.regression_model import RegressionEngine
from detection.anomaly_detector import AnomalyDetector
from eventlog.event_logger import EventLogger
from visualization.plotter import Plotter

import pandas as pd
import numpy as np

def main():
    # Load and clean data
    df = load_data()
    axes_cols = [f'Axis{i}' for i in range(1, 9)]
    df_clean = df.dropna(subset=axes_cols + ['Elapsed']).copy()

    # Normalize and standardize
    df_clean = normalize(df_clean, axes_cols)
    df_clean = standardize(df_clean, axes_cols)

    # Train regression models
    model = RegressionEngine()
    model.train(df_clean, axes_cols)

    # Calculate thresholds from residuals
    thresholds = {}
    for axis in axes_cols:
        predicted = model.predict(df, axis)
        residual = df[axis] - predicted
        std = residual.std()
        thresholds[axis] = {
            'MinC': std * THRESHOLDS["alert_multiplier"],
            'MaxC': std * THRESHOLDS["error_multiplier"]
        }

    # Generate synthetic test data
    n_test = 100
    elapsed_test = np.linspace(df['Elapsed'].min(), df['Elapsed'].max(), n_test)
    synthetic = pd.DataFrame({'Elapsed': elapsed_test})
    synthetic['Time'] = pd.date_range(start=df['Time'].iloc[-1] + pd.Timedelta(seconds=2), periods=n_test, freq='2s')

    for axis in axes_cols:
        mean = df[axis].mean()
        std = df[axis].std()
        synthetic[axis] = np.random.normal(loc=mean, scale=std, size=n_test)

    synthetic = normalize(synthetic, axes_cols)
    synthetic = standardize(synthetic, axes_cols)

    # Detect anomalies
    detector = AnomalyDetector(THRESHOLDS)
    full_event_log = []

    for axis in axes_cols:
        predicted = model.predict(synthetic, axis)
        residual = synthetic[axis] - predicted
        alerts, errors = detector.detect_events(residual)
        events = EventLogger.log_events(synthetic, axis, alerts, errors)
        full_event_log.extend(events)

    # Visualize results
    Plotter.plot_with_events(synthetic, model.models, axes_cols, full_event_log)

    # Export event log
    event_df = EventLogger.export_to_csv(full_event_log)
    print(event_df.head())

if __name__ == "__main__":
    main()
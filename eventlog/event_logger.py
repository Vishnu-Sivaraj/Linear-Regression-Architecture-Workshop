import pandas as pd
import os

class EventLogger:
    @staticmethod
    def log_events(synthetic, axis, alerts, errors):
        event_log = []
        for start, end in alerts + errors:
            if 0 <= start < len(synthetic['Time']) and 0 <= end < len(synthetic['Time']):
                event_log.append([
                    axis,
                    synthetic['Time'].iloc[start],
                    synthetic['Time'].iloc[end],
                    'Error' if (start, end) in errors else 'Alert',
                    (end - start) * 2
                ])
        return event_log

    @staticmethod
    def export_to_csv(event_log, path="../data/event_log.csv"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        event_df = pd.DataFrame(event_log, columns=['Axis', 'Start', 'End', 'Type', 'Duration'])
        event_df.to_csv(path, index=False)
        return event_df
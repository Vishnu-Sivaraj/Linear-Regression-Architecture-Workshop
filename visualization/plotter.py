import matplotlib.pyplot as plt

class Plotter:
    @staticmethod
    def plot_with_events(synthetic, models, axes_cols, event_log):
        for axis in axes_cols:
            plt.figure(figsize=(10, 4))
            plt.plot(synthetic['Elapsed'], synthetic[axis], label='Actual')
            plt.plot(synthetic['Elapsed'], models[axis].predict(synthetic[['Elapsed']]), label='Predicted')

            for event in event_log:
                if event[0] == axis:
                    color = 'red' if event[3] == 'Error' else 'yellow'
                    plt.axvspan(event[1], event[2], color=color, alpha=0.3)
                    plt.text(event[1], max(synthetic[axis]), f"{event[3]} ({event[4]}s)", fontsize=8)

            plt.title(f'{axis} with Alerts/Errors')
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.show()
from feature_engineer import FeatureEngineer
import pandas as pd

def main():

    df = pd.DataFrame({
        "timestamp": ["2026-01-01", "2026-01-02", "2026-01-03"],
        "location": ["VIC", "VIC", "NSW"],
        "severity": [3, 5, 8],
        "duration_hours": [2, 4, 6],
        "cyber_incidents": [10, 15, 30]
    })

    fe = FeatureEngineer(df)
    result = fe.run()

    print("\nFINAL OUTPUT:")
    print(result.head())


if __name__ == "__main__":
    main()
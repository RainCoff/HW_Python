import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_FILE = Path(__file__).with_name("events.json")


def main() -> None:
    with DATA_FILE.open(encoding="utf-8") as file:
        data = json.load(file)

    events_df = pd.DataFrame(data["events"])

    figure, axis = plt.subplots(figsize=(12, 6))
    sns.countplot(data=events_df, y="signature", ax=axis)
    axis.set(
        title="Распределение типов событий безопасности",
        xlabel="Количество событий",
        ylabel="Тип события",
    )
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()

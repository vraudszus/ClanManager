from datetime import timedelta, datetime
import pandas as pd

DATETIME_FORMAT = "%d.%m.%Y %H:%M:%S"


def append_rating_history(rating_history_path: str, rating: pd.DataFrame):
    now = datetime.utcnow()
    rating.rename(now.strftime(DATETIME_FORMAT), inplace=True)
    try:
        rating_history = pd.read_csv(rating_history_path, sep=";", index_col=0)
        rating_history = pd.concat([rating_history, rating], axis=1)
    except FileNotFoundError:
        rating_history = rating.to_frame()
    rating_history.to_csv(rating_history_path, sep=";", float_format="%.0f")


def filter_close_timestamps(rating_history: pd.DataFrame):
    columns_to_drop = []
    for i, timestamp in enumerate(rating_history.columns):
        if i > 0 and timestamp - rating_history.columns[i - 1] < timedelta(hours=6):
            columns_to_drop.append(rating_history.columns[i - 1])
    rating_history.drop(columns_to_drop, inplace=True, axis="columns")
    return rating_history

"""Einfache, langsame Trend-Strategien (Tageskerzen) als Gegenprobe zu NFI/NASMAO. Nur Long, ohne Hebel."""
import numpy as np
from pandas import DataFrame
from freqtrade.strategy import IStrategy


class _Base(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = "1d"
    can_short = False
    minimal_roi = {"0": 100}
    stoploss = -0.99
    use_exit_signal = True
    process_only_new_candles = True
    startup_candle_count = 210

    def leverage(self, pair, current_time, current_rate, proposed_leverage, max_leverage, entry_tag, side, **kwargs):
        return 1.0


class SMA100(_Base):
    N = 100

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ma"] = dataframe["close"].rolling(self.N).mean()
        return dataframe

    def populate_entry_trend(self, dataframe, metadata):
        dataframe.loc[(dataframe["close"] > dataframe["ma"]) & (dataframe["volume"] > 0), "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe, metadata):
        dataframe.loc[dataframe["close"] < dataframe["ma"], "exit_long"] = 1
        return dataframe


class SMA200(SMA100):
    N = 200


class DON55(_Base):
    """Donchian-Ausbruch: Einstieg ueber dem 55-Tage-Hoch, Ausstieg unter dem 20-Tage-Tief."""
    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["hi55"] = dataframe["high"].rolling(55).max().shift(1)
        dataframe["lo20"] = dataframe["low"].rolling(20).min().shift(1)
        return dataframe

    def populate_entry_trend(self, dataframe, metadata):
        dataframe.loc[(dataframe["close"] > dataframe["hi55"]) & (dataframe["volume"] > 0), "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe, metadata):
        dataframe.loc[dataframe["close"] < dataframe["lo20"], "exit_long"] = 1
        return dataframe

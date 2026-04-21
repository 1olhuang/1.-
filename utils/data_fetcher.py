import akshare as ak
import pandas as pd
import plotly.graph_objects as go


def get_stock_daily(symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
    df = ak.stock_zh_a_daily(symbol=symbol, start_date=start_date, end_date=end_date)
    df["date"] = pd.to_datetime(df["date"])
    return df


def build_candlestick(df: pd.DataFrame, title: str) -> go.Figure:
    fig = go.Figure(data=[go.Candlestick(
        x=df["date"],
        open=df["open"], high=df["high"],
        low=df["low"],   close=df["close"],
        increasing_line_color="red",
        decreasing_line_color="green",
    )])
    fig.update_layout(
        title=title,
        xaxis_title="日期", yaxis_title="价格",
        xaxis_rangeslider_visible=False,
        height=500,
    )
    return fig


def get_financial_indicator(symbol: str, start_year: str) -> pd.DataFrame:
    return ak.stock_financial_analysis_indicator(symbol=symbol, start_year=start_year)


def get_macro(indicator: str) -> pd.DataFrame:
    mapping = {
        "中国GDP": ak.macro_china_gdp,
        "中国CPI": ak.macro_china_cpi_monthly,
        "中国PMI制造业": ak.macro_china_pmi_yearly,
    }
    return mapping[indicator]()


def get_watchlist_quote(code: str) -> dict:
    prefix = "sh" if code.startswith("6") else "sz"
    df = ak.stock_zh_a_daily(
        symbol=prefix + code,
        start_date="20250101",
        end_date=pd.Timestamp.today().strftime("%Y%m%d"),
    )
    if len(df) >= 2:
        latest, prev = df.iloc[-1], df.iloc[-2]
        chg = (latest["close"] - prev["close"]) / prev["close"] * 100
        return {
            "代码": code,
            "最新价": round(latest["close"], 2),
            "涨跌幅(%)": round(chg, 2),
            "成交量": int(latest["volume"]),
            "日期": str(latest["date"]),
        }
    return {"代码": code, "最新价": "-", "涨跌幅(%)": "-", "成交量": "-", "日期": "-"}

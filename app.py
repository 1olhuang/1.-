import pandas as pd
import streamlit as st

from utils.ai_service import chat
from utils.data_fetcher import (
    build_candlestick,
    get_financial_indicator,
    get_macro,
    get_stock_daily,
    get_watchlist_quote,
)
from utils.storage import load_watchlist, save_watchlist

st.set_page_config(page_title="金融终端", layout="wide")
st.title("📈 中文金融终端")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["A股行情", "财务分析", "宏观经济", "自选股", "AI对话"])

# ── Tab 1: A股行情 ──────────────────────────────────────────
with tab1:
    col1, col2, col3 = st.columns([2, 2, 1])
    with col1:
        symbol = st.text_input("股票代码（如 sh000001 / sz000001）", value="sh000001")
    with col2:
        start = st.date_input("开始日期", value=pd.Timestamp("2025-01-01"))
        end = st.date_input("结束日期", value=pd.Timestamp("2026-04-20"))
    with col3:
        st.write("")
        st.write("")
        query = st.button("查询行情")

    if query:
        with st.spinner("获取数据中..."):
            try:
                df = get_stock_daily(symbol, start.strftime("%Y%m%d"), end.strftime("%Y%m%d"))
                st.plotly_chart(build_candlestick(df, f"{symbol} K线图"), use_container_width=True)
                st.dataframe(df.tail(10), use_container_width=True)
            except Exception as e:
                st.error(f"获取失败：{e}")

# ── Tab 2: 财务分析 ─────────────────────────────────────────
with tab2:
    col1, col2 = st.columns([2, 1])
    with col1:
        stock_code = st.text_input("股票代码（6位，如 000001）", value="000001")
        year = st.selectbox("起始年份", ["2024", "2023", "2022", "2021"])
    with col2:
        st.write("")
        st.write("")
        st.write("")
        query2 = st.button("查询财务")

    if query2:
        with st.spinner("获取财务数据..."):
            try:
                st.dataframe(get_financial_indicator(stock_code, year), use_container_width=True)
            except Exception as e:
                st.error(f"获取失败：{e}")

# ── Tab 3: 宏观经济 ─────────────────────────────────────────
with tab3:
    indicator = st.selectbox("选择指标", ["中国GDP", "中国CPI", "中国PMI制造业"])
    if st.button("查询宏观数据"):
        with st.spinner("获取宏观数据..."):
            try:
                st.dataframe(get_macro(indicator), use_container_width=True)
            except Exception as e:
                st.error(f"获取失败：{e}")

# ── Tab 4: 自选股 ───────────────────────────────────────────
with tab4:
    if "watchlist" not in st.session_state:
        st.session_state.watchlist = load_watchlist()

    col1, col2 = st.columns([3, 1])
    with col1:
        new_code = st.text_input("添加股票代码（6位，如 000001）", key="wl_input")
    with col2:
        st.write("")
        st.write("")
        if st.button("添加"):
            code = new_code.strip()
            if code and code not in st.session_state.watchlist:
                st.session_state.watchlist.append(code)
                save_watchlist(st.session_state.watchlist)
                st.rerun()

    if st.session_state.watchlist:
        if st.button("刷新行情"):
            st.rerun()

        rows = []
        for code in st.session_state.watchlist:
            try:
                rows.append(get_watchlist_quote(code))
            except Exception:
                rows.append({"代码": code, "最新价": "获取失败", "涨跌幅(%)": "-", "成交量": "-", "日期": "-"})

        df_wl = pd.DataFrame(rows)

        def color_chg(val):
            try:
                v = float(val)
                return f"color: {'red' if v > 0 else 'green' if v < 0 else 'black'}"
            except Exception:
                return ""

        st.dataframe(df_wl.style.map(color_chg, subset=["涨跌幅(%)"]), use_container_width=True)

        del_code = st.selectbox("选择要删除的股票", st.session_state.watchlist, key="wl_del")
        if st.button("删除"):
            st.session_state.watchlist.remove(del_code)
            save_watchlist(st.session_state.watchlist)
            st.rerun()
    else:
        st.info("自选股列表为空，请添加股票代码。")

# ── Tab 5: AI对话 ───────────────────────────────────────────
with tab5:
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.button("清空对话"):
        st.session_state.messages = []
        st.rerun()

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("问我任何金融问题，例如：茅台最近业绩怎么样？")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner("思考中..."):
                try:
                    answer = chat(st.session_state.messages)
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                except Exception as e:
                    st.error(f"调用失败：{e}")

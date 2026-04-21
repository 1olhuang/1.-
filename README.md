# 中文金融终端

基于 AkShare + Streamlit 构建的轻量级中文金融数据终端。

## 功能

- A股K线图（蜡烛图）
- 财务指标分析
- 宏观经济数据（GDP / CPI / PMI）
- 自选股列表（持久化，涨跌幅标色）
- AI金融对话（DeepSeek）

## 安装

```bash
pip install -r requirements.txt
```

配置 API Key：

```bash
cp .env.example .env
# 编辑 .env，填入 DEEPSEEK_API_KEY
```

## 运行

```bash
streamlit run app.py
```

浏览器访问 http://localhost:8501

import streamlit as st

st.set_page_config(page_title="自駕車決策專家系統", layout="centered")

st.title("🚗 自駕車 TTC 與號誌決策系統")
st.markdown("基於「碰撞時間 (TTC)」與「交通號誌」的基礎專家系統模型。")

# 1. 狀態感知輸入
st.header("1. 狀態感知 (Perception)")
speed_kmh = st.slider("當前車速 (km/h)", min_value=0, max_value=120, value=50)
distance_m = st.slider("前方障礙物距離 (公尺)", min_value=1, max_value=100, value=30)
traffic_light = st.radio("前方路口號誌", ["綠燈 (Green)", "黃燈 (Yellow)", "紅燈 (Red)"], horizontal=True)

# 2. 風險評估計算
speed_ms = speed_kmh / 3.6
ttc = distance_m / speed_ms if speed_ms > 0 else 999.0

st.header("2. 風險評估 (Risk Assessment)")
st.write(f"👉 **碰撞時間 (TTC):** `{ttc:.2f} 秒` (低於 2 秒屬極度危險)")

# 3. 決策邏輯推論
st.header("3. 行為決策 (Action Decision)")

if traffic_light == "紅燈 (Red)":
    st.error("🛑 決策：【完全煞停】 (路口紅燈，停止線前待命)")
elif ttc < 2.0:
    st.error("🚨 決策：【緊急煞車】 (TTC 過短，即將發生追撞！觸發 AEB 系統)")
elif ttc < 5.0:
    st.warning("⚠️ 決策：【減速避讓】 (安全距離縮短，啟動預防性煞車)")
elif traffic_light == "黃燈 (Yellow)":
    st.warning("⚠️ 決策：【減速準備停止】 (號誌變換，準備於路口前停下)")
else:
    st.success("✅ 決策：【維持巡航】 (路況安全，依速限行駛)")
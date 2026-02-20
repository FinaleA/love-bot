import streamlit as st
import pandas as pd
import random

# --- 1. 初始化数据 ---
if 'restaurant_db' not in st.session_state:
    st.session_state.restaurant_db = [
        {"餐厅名称": "草声饭局", "菜系": "云南菜", "描述": "好吃，香辣", "位置": "东门"},
        {"餐厅名称": "NomNom", "菜系": "马来西亚菜", "描述": "海南鸡饭", "位置": "南门"},
        {"餐厅名称": "李记湘菜馆", "菜系": "湘菜", "描述": "份量很小，味道不错", "位置": "川大望江"}
    ]

# 状态管理：控制“新增/编辑弹窗”的显隐，以及记录当前操作的是哪一行
if 'form_mode' not in st.session_state:
    st.session_state.form_mode = None  # None, "Add", 或 "Edit"
if 'edit_index' not in st.session_state:
    st.session_state.edit_index = -1

# --- 2. 页面头部 ---
col_left, col_right = st.columns([2, 2]) # 左边占1份宽，右边占2份宽

with col_left:
    # 这里放一张可爱的头像或图标
    st.image("IMG_0061.PNG")

with col_right:
    st.title("恋爱决策助手❤️")
    st.write("⚡️ & ☁️ 下次约会吃什么？")

# --- 3. 列表展示与操作 (重点逻辑) ---
# 为了支持“编辑/删除”按钮，我们不用 st.table，改用 columns 布局模拟表格
st.markdown("### 🍴 我的餐厅库")

# 表头
h1, h2, h3, h4, h5 = st.columns([2, 1, 2, 1, 1.5])
h1.write("**餐厅名称**")
h2.write("**菜系**")
h3.write("**描述**")
h4.write("**位置**")
h5.write("**操作**")

# 遍历数据并渲染行
for idx, item in enumerate(st.session_state.restaurant_db):
    c1, c2, c3, c4, c5 = st.columns([2, 1, 2, 1, 1.5])
    c1.write(item["餐厅名称"])
    c2.write(item["菜系"])
    c3.write(item["描述"])
    c4.write(item["位置"])

    # 在操作列放两个小按钮
    btn_edit, btn_del = c5.columns(2)
    if btn_edit.button("📝", key=f"edit_{idx}"):
        st.session_state.form_mode = "Edit"
        st.session_state.edit_index = idx
        st.rerun()
    if btn_del.button("🗑️", key=f"del_{idx}"):
        st.session_state.restaurant_db.pop(idx)  # 这里的 pop 就是删除第 idx 行
        st.rerun()

st.divider()

# --- 4. 底部主操作按钮 ---
col_a, col_b = st.columns([1, 1])
if col_a.button("+ Add (新建项目)", use_container_width=True):
    st.session_state.form_mode = "Add"
    st.rerun()

if col_b.button("🎲 PICK (随机选择)", use_container_width=True):
    if st.session_state.restaurant_db:
        res = random.choice(st.session_state.restaurant_db)
        st.balloons()
        st.success(f"命中目标：今天去吃 **{res['餐厅名称']}**！")
    else:
        st.error("池子空了，快去加菜！")

# --- 5. 模拟弹窗 (新增/编辑表单) ---
if st.session_state.form_mode:
    # 如果是编辑模式，先填充旧数据；如果是新增，就给空字符串
    if st.session_state.form_mode == "Edit":
        current_data = st.session_state.restaurant_db[st.session_state.edit_index]
        st.subheader("📝 编辑餐厅信息")
    else:
        current_data = {"餐厅名称": "", "菜系": "", "描述": "", "位置": ""}
        st.subheader("➕ 新增餐厅")

    with st.form("my_form"):
        name = st.text_input("餐厅名称*", value=current_data["餐厅名称"])
        style = st.text_input("菜系", value=current_data["菜系"])
        desc = st.text_area("描述", value=current_data["描述"])
        loc = st.text_input("位置", value=current_data["位置"])

        f1, f2 = st.columns(2)
        if f1.form_submit_button("保存"):
            if name:
                new_data = {"餐厅名称": name, "菜系": style, "描述": desc, "位置": loc}
                if st.session_state.form_mode == "Edit":
                    st.session_state.restaurant_db[st.session_state.edit_index] = new_data
                else:
                    st.session_state.restaurant_db.append(new_data)
                st.session_state.form_mode = None
                st.rerun()
            else:
                st.error("名称必填！")
        if f2.form_submit_button("取消"):
            st.session_state.form_mode = None
            st.rerun()
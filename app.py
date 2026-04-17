
import streamlit as st
import time
from io import StringIO
from faxiaowu_agent import get_agent

# 页面配置
st.set_page_config(
    page_title="法小悟AI法律助手",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
def load_css():
    st.markdown("""
    <style>
        /* 主样式 */
        .main-header {
            background: linear-gradient(135deg, #1a237e 0%, #283593 100%);
            color: white;
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
        }
        /* 侧边栏样式 */
        .sidebar .sidebar-content {
            background-color: #f8f9fa;
        }
        .nav-btn {
            width: 100%;
            margin: 0.5rem 0;
            padding: 1rem;
            border: none;
            border-radius: 8px;
            background: white;
            color: #333;
            text-align: left;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .nav-btn:hover {
            background: #e3f2fd;
            transform: translateX(5px);
        }
        .nav-btn.active {
            background: #1a237e;
            color: white;
        }
        /* 聊天气泡样式 */
        .user-message {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 18px;
            border-radius: 20px 20px 5px 20px;
            margin: 10px 0 10px auto;
            max-width: 80%;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .ai-message {
            background: white;
            color: #333;
            padding: 12px 18px;
            border-radius: 20px 20px 20px 5px;
            margin: 10px auto 10px 0;
            max-width: 80%;
            border-left: 4px solid #1a237e;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        /* 卡片样式 */
        .card {
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin: 1rem 0;
        }
        /* 按钮样式 */
        .stButton > button {
            background: linear-gradient(135deg, #1a237e 0%, #283593 100%);
            color: white;
            border: none;
            padding: 0.75rem 2rem;
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(26, 35, 126, 0.3);
        }
        /* 上传区域样式 */
        .upload-area {
            border: 2px dashed #1a237e;
            border-radius: 10px;
            padding: 3rem 2rem;
            text-align: center;
            background: #f8f9fa;
            margin: 1rem 0;
        }
        /* 响应区域样式 */
        .response-area {
            background: linear-gradient(135deg, #f5f7fa 0%, #e4e8f0 100%);
            padding: 1.5rem;
            border-radius: 10px;
            border-left: 4px solid #1a237e;
            margin: 1rem 0;
        }
        /* 加载动画 */
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #1a237e;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        /* 标签样式 */
        .tag {
            display: inline-block;
            background: #e3f2fd;
            color: #1a237e;
            padding: 0.25rem 0.75rem;
            border-radius: 15px;
            font-size: 0.85rem;
            margin: 0.25rem;
        }
        /* 功能图标 */
        .feature-icon {
            font-size: 2rem;
            margin-right: 1rem;
            vertical-align: middle;
        }
    </style>
    """, unsafe_allow_html=True)

def initialize_session_state():
    """初始化session state"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "智能法律咨询"
    if 'uploaded_contract' not in st.session_state:
        st.session_state.uploaded_contract = None
    if 'agent' not in st.session_state:
        st.session_state.agent = get_agent()
    # 修复：初始化knowledge_topic，防止报错
    if 'knowledge_topic' not in st.session_state:
        st.session_state.knowledge_topic = ''

def render_header():
    """渲染页面头部"""
    st.markdown("""
    <div class="main-header">
        <h1 style="margin: 0;">⚖️ 法小悟AI法律助手</h1>
        <p style="opacity: 0.9; font-size: 1.1rem; margin-top: 1rem;">
            基于腾讯开悟大模型打造的普惠型AI法律咨询助手，聚焦法律AI应用创新实践。
            面向普通个人、职场人群及小微企业提供轻量化法律服务，解决法律知识薄弱、
            咨询成本高、合同审查效率低等痛点。
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <h2 style="color: #1a237e; margin: 0;"> 功能导航</h2>
            <p style="color: #666; font-size: 0.9rem;">选择您需要的服务</p>
        </div>
        <hr style="margin: 1rem 0;">
        """, unsafe_allow_html=True)
        # 导航按钮
        pages = [
            (" 智能法律咨询", "智能法律咨询", "专业的法律问题咨询"),
            (" 合同风险审查", "合同风险审查", "自动识别合同风险点"),
            (" 法律文书生成", "法律文书生成", "快速生成规范法律文书"),
            (" 法律知识科普", "法律知识科普", "通俗易懂的法律知识")
        ]
        for icon, page_name, description in pages:
            is_active = st.session_state.current_page == page_name
            active_class = "active" if is_active else ""
            if st.button(
                    f"**{page_name}**  \n{description}",
                    key=page_name,
                    use_container_width=True
            ):
                st.session_state.current_page = page_name
                st.session_state.messages = []
                st.rerun()
        st.markdown("---")
        # 功能说明
        with st.expander("ℹ️ 使用说明"):
            st.markdown("""
            **智能法律咨询**  
            • 输入您的法律问题  
            • 获取专业法律意见  
            • 包含结论+分析+建议  
            **合同风险审查**  
            • 上传合同文本文件  
            • 自动识别风险条款  
            • 提供修改建议  
            **法律文书生成**  
            • 选择文书类型  
            • 填写基本信息  
            • 生成规范文书  
            **法律知识科普**  
            • 选择或输入知识点  
            • 通俗易懂的解释  
            • 搭配生活案例  
            """)
        # 技术信息
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; color: #666;">
            <small>Powered by 腾讯开悟大模型</small><br>
            <small>法小悟AI法律助手</small>
        </div>
        """, unsafe_allow_html=True)

def render_legal_consultation():
    """渲染智能法律咨询页面"""
    st.markdown("###  智能法律咨询")
    st.markdown("输入您的法律问题，AI将为您提供专业的法律分析、结论和建议")
    # 聊天历史
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f'<div class="user-message">{message["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="ai-message">{message["content"]}</div>', unsafe_allow_html=True)
    # 输入区域
    st.markdown("---")
    col1, col2 = st.columns([4, 1])
    with col1:
        user_input = st.text_area(
            "请输入您的法律问题：",
            height=120,
            placeholder="例如：租房押金不退怎么办？\n公司拖欠工资如何维权？\n交通事故责任如何划分？\n劳动合同解除有哪些注意事项？",
            key="consultation_input"
        )
    with col2:
        st.markdown("<br>" * 2, unsafe_allow_html=True)
        send_button = st.button(" 发送咨询", use_container_width=True)

    # 处理发送
    if send_button and user_input.strip():
        with st.spinner("AI正在分析您的问题..."):
            st.session_state.messages.append({"role": "user", "content": user_input})
            response = st.session_state.agent.legal_consultation(user_input)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()

def render_contract_review():
    """渲染合同风险审查页面"""
    st.markdown("###  合同风险审查")
    st.markdown("上传合同文本，AI将自动识别风险点并提供专业修改建议")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="upload-area">', unsafe_allow_html=True)
        st.markdown("###  上传合同文件")
        st.markdown("支持TXT格式，建议文件大小不超过5MB")
        uploaded_file = st.file_uploader(
            "选择文件",
            type=['txt'],
            label_visibility="collapsed"
        )
        st.markdown('</div>', unsafe_allow_html=True)
        if uploaded_file is not None:
            stringio = StringIO(uploaded_file.getvalue().decode("utf-8"))
            contract_text = stringio.read()
            st.session_state.uploaded_contract = contract_text
            st.success(f"✅ 已上传文件: {uploaded_file.name}")
            st.info(f" 文本长度: {len(contract_text)} 字符")
    with col2:
        st.markdown("###  审查范围")
        st.markdown("""
        <div class="card">
        <h4> AI将审查以下内容：</h4>
        <p><span class="tag"> 高风险条款</span>
        <span class="tag">🟡 中风险条款</span>
        <span class="tag">🟢 低风险条款</span></p>
        <h4> 审查重点：</h4>
        <ul>
        <li>权利义务不对等条款</li>
        <li>模糊不清的责任约定</li>
        <li>违约条款公平性</li>
        <li>争议解决方式</li>
        <li>重要条款缺失</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    if st.session_state.uploaded_contract:
        st.markdown("---")
        with st.expander(" 查看合同内容"):
            st.text_area("合同原文", st.session_state.uploaded_contract, height=200)
        if st.button(" 开始智能审查", use_container_width=True, type="primary"):
            with st.spinner("AI正在深度分析合同内容..."):
                response = st.session_state.agent.contract_review(
                    st.session_state.uploaded_contract
                )
                st.markdown("###  审查报告")
                st.markdown('<div class="response-area">', unsafe_allow_html=True)
                st.markdown(response)
                st.markdown('</div>', unsafe_allow_html=True)
                st.download_button(
                    label=" 下载审查报告",
                    data=response,
                    file_name=f"合同审查报告_{int(time.time())}.md",
                    mime="text/markdown"
                )

def render_document_generation():
    """渲染法律文书生成页面"""
    st.markdown("###  法律文书生成")
    st.markdown("选择文书类型并填写基本信息，AI将为您生成规范的法律文书")
    col1, col2 = st.columns([1, 1])
    with col1:
        document_type = st.selectbox(
            " 选择文书类型",
            ["合同", "起诉状", "借条", "答辩状", "协议", "律师函", "调解协议", "授权委托书"],
            index=0,
            help="选择您需要生成的法律文书类型"
        )
        info_templates = {
            "合同": "请提供：双方信息、合同标的、金额、期限、权利义务等",
            "起诉状": "请提供：原被告信息、诉讼请求、事实与理由、证据等",
            "借条": "请提供：借款人、出借人、金额、期限、利息、担保等",
            "答辩状": "请提供：答辩人信息、答辩意见、事实理由、证据等",
            "协议": "请提供：协议各方、协议内容、权利义务、违约责任等",
            "律师函": "请提供：委托人、对方信息、事实情况、法律依据、要求等",
            "调解协议": "请提供：各方信息、争议事项、调解方案、履行方式等",
            "授权委托书": "请提供：委托人、受托人、授权事项、权限范围、期限等"
        }
        st.info(f" {info_templates[document_type]}")
    with col2:
        st.markdown("###  文书模板")
        st.markdown(f"""
        <div class="card">
        <h4> {document_type}模板</h4>
        <p>AI将根据您提供的信息生成标准的{document_type}，包含：</p>
        <ul>
        <li>✅ 规范的格式结构</li>
        <li>✅ 完整的法律要素</li>
        <li>✅ 准确的法律术语</li>
        <li>✅ 必要的填写提示</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    user_info = st.text_area(
        " 请输入相关信息：",
        height=200,
        placeholder=f"请填写生成{document_type}所需的信息，例如：\n\n1. 甲方：张三，身份证号：...\n2. 乙方：李四，身份证号：...\n3. 合同标的：房屋租赁\n4. 租赁地址：XX市XX区XX路XX号\n5. 租赁期限：2024年1月1日至2024年12月31日\n6. 月租金：3000元\n7. 支付方式：押一付三\n8. 其他约定：...",
        help="请尽可能提供完整的信息，以便生成更准确的文书"
    )
    if st.button(" 生成法律文书", use_container_width=True, type="primary"):
        if user_info.strip():
            with st.spinner(f"AI正在生成{document_type}..."):
                response = st.session_state.agent.generate_document(document_type, user_info)
                st.markdown(f"###  生成的{document_type}")
                st.markdown('<div class="response-area">', unsafe_allow_html=True)
                st.text_area(
                    "文书内容",
                    response,
                    height=400,
                    key="document_content"
                )
                st.markdown('</div>', unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    st.download_button(
                        label=" 下载文书",
                        data=response,
                        file_name=f"{document_type}_{int(time.time())}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                with col2:
                    if st.button(" 重新生成", use_container_width=True):
                        st.rerun()
        else:
            st.warning("⚠️ 请输入相关信息以生成文书")

def render_legal_knowledge():
    """渲染法律知识科普页面"""
    st.markdown("###  法律知识科普")
    st.markdown("输入您想了解的法律知识点，AI将用通俗易懂的方式为您讲解")
    # 热门法律主题
    st.markdown("####  热门法律主题")
    topics_col1, topics_col2, topics_col3 = st.columns(3)
    popular_topics = [
        ("劳动合同法", "劳动合同签订、解除、赔偿等"),
        ("婚姻家庭法", "离婚、财产分割、抚养权等"),
        ("消费者权益", "假货维权、欺诈赔偿、七天无理由等"),
        ("民间借贷", "合法利息、借条规范、追讨方法等"),
        ("交通事故", "责任认定、赔偿计算、保险理赔等"),
        ("房屋租赁", "押金退还、提前解约、维修责任等"),
        ("网络购物", "退换货规则、假货索赔、平台责任等"),
        ("知识产权", "版权保护、商标侵权、专利维权等")
    ]
    for i, (topic, desc) in enumerate(popular_topics):
        col = [topics_col1, topics_col2, topics_col3][i % 3]
        with col:
            if st.button(
                    f"**{topic}**  \n{desc}",
                    use_container_width=True,
                    key=f"topic_{i}"
            ):
                st.session_state.knowledge_topic = topic
    st.markdown("---")

    # 自定义输入
    col1, col2 = st.columns([3, 1])
    with col1:
        knowledge_topic = st.text_input(
            " 或输入其他法律知识点：",
            value=st.session_state.get('knowledge_topic', ''),
            placeholder="例如：什么是正当防卫？试用期规定有哪些？定金和订金的区别？加班工资怎么算？"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        start_btn = st.button(" 开始科普", use_container_width=True, type="primary")

    if start_btn:
        if knowledge_topic.strip():
            with st.spinner("AI正在准备科普内容..."):
                response = st.session_state.agent.legal_knowledge(knowledge_topic)
            # 结果独占整行展示
            st.markdown(f"###  法律知识：{knowledge_topic}")
            st.markdown('<div class="response-area">', unsafe_allow_html=True)
            st.markdown(response)
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.warning("⚠️ 请输入您想了解的法律知识点")

def render_footer():
    """渲染页脚"""
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <p style="font-size: 0.9rem; margin: 0.5rem 0;">
            ⚠️ 免责声明：本AI助手提供的法律信息仅供参考，不构成正式法律意见。<br>
            如有具体法律问题，请咨询专业律师或相关法律机构。
        </p>
        <p style="font-size: 0.8rem; margin: 0.5rem 0; opacity: 0.7;">
            Powered by 腾讯开悟大模型 • 法小悟AI法律助手 • © 2024
        </p>
    </div>
    """, unsafe_allow_html=True)

def main():
    """主函数"""
    load_css()
    initialize_session_state()
    render_header()
    render_sidebar()
    if st.session_state.current_page == "智能法律咨询":
        render_legal_consultation()
    elif st.session_state.current_page == "合同风险审查":
        render_contract_review()
    elif st.session_state.current_page == "法律文书生成":
        render_document_generation()
    elif st.session_state.current_page == "法律知识科普":
        render_legal_knowledge()
    render_footer()

if __name__ == "__main__":
    main()


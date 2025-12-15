import streamlit as st
from datetime import datetime, timedelta, time

# 页面配置
st.set_page_config(page_title="个人简历生成器", page_icon="📄", layout="wide")

# 主体布局
c1, c2 = st.columns([1, 2], gap="large")

# 左侧：表单输入区
with c1:
    st.header("📝 简历信息填写")
    
    # 1. 基础信息
    st.markdown("### 基础信息")
    name = st.text_input("姓名*", placeholder="请输入你的姓名", autocomplete="name")
    gender = st.radio("性别", ["女", "男"], horizontal=True)
    
    # 出生日期
    birth_max = datetime.now() - timedelta(days=365*18)
    birth_min = datetime.now() - timedelta(days=365*100)
    birth_date = st.date_input(
        "出生日期",
        value=None,
        min_value=birth_min.date(),
        max_value=birth_max.date()
    )
    
    # 年龄
    if birth_date:
        age = (datetime.now().date() - birth_date).days // 365
        age = st.number_input("年龄", min_value=18, max_value=100, value=age, disabled=True)
    else:
        age = st.number_input("年龄", min_value=18, max_value=100, value=21)
    
    phone = st.text_input("联系电话", placeholder="138XXXX1234")
    email = st.text_input("电子邮箱", placeholder="example@xxx.com")
    education = st.selectbox("最高学历", ["高中", "专科", "本科", "硕士", "博士"], index=2)
    
    # 2. 求职意向
    st.markdown("### 求职意向")
    job_intention = st.selectbox("意向岗位", ["前端开发", "后端开发", "测试工程师", "产品经理", "运营"], index=0)
    expect_salary = st.slider("期望薪资（K）", 3, 30, (4, 10))
    work_city = st.multiselect(
        "意向工作城市",
        ["上海", "广州", "深圳","重庆", "杭州", "成都","佛山","南宁"],
        ["深圳", "广州"],
        format_func=lambda x: f"{x}市"
    )
    
    # 3. 个人能力
    st.markdown("### 个人能力")
    skills = st.multiselect(
        "专业技能",
        ["Python", "Java", "HTML/CSS", "JavaScript", "MySQL","Streamlit"],
        ["HTML/CSS", "MySQL"],
        max_selections=5
    )
    english_level = st.select_slider(
        "英语水平",
        options=["零基础", "四级", "六级", "雅思6.5+", "托福90+"],
        value="四级"
    )
    self_evaluation = st.text_area(
        "自我评价",
        placeholder="请简述你的个人优势、职业规划等（最多500字）",
        height=120,
        max_chars=500
    )
    
    # 4. 证书信息
    st.markdown("### 证书信息")
    certificates = st.multiselect(
        "证书",
        ["大学英语四级","计算机二级", "计算机三级", "信息处理技术员","数据库系统工程师"],
        format_func=lambda x: f"{x}"
    )

    # 头像上传
    st.markdown("### 头像上传")
    avatar_file = st.file_uploader(
        "上传头像（支持jpg/png格式）",
        type=["jpg", "jpeg", "png"],
        help="建议上传正方形头像，大小不超过2MB"
    )

# 右侧：简历预览区
with c2:
    st.header("🖥️ 简历预览")
    
    #st.markdown('***')
    # 替换所有 st.markdown('***')颜色可自定义）
    st.markdown('<hr style="border: none; border-top: 2px solid #3498db;"/>', unsafe_allow_html=True)
    
    # 姓名标题
    st.markdown(f"<h3 style='color:#2c3e50;'>{name if name else '未填写姓名'}</h3>", unsafe_allow_html=True)
    
    # 基础信息预览（拆分为左右两列）
    r1, r2 = st.columns(2)
    
    # r1区域
    with r1:
        if avatar_file:
            # 直接用st.image指定width
            st.image(avatar_file, width=150)
            st.markdown("<style>div[data-testid='stImage'] {height:180px;}</style>", unsafe_allow_html=True)
        else:
            # 无头像时的占位框
            st.markdown(f"""
                <div style="width:150px; height:180px; border:1px solid #ddd; background:#f9f9f9;
                            display:flex; align-items:center; justify-content:center; color:#999;">
                    暂无头像
                </div>
            """, unsafe_allow_html=True)
        
        # 电话/邮箱/出生日期
        st.markdown(f"📞**电话**：{phone if phone else '未填写'}")
        st.markdown(f"📧**邮箱**：{email if email else '未填写'}")
        st.markdown(f"🎂**出生日期**：{birth_date if birth_date else '未填写'}")
    
    # r2区域
    with r2:
        st.markdown(f"⚥**性别**：{gender}")
        st.markdown(f"👩🏻‍🎓**学历**：{education}")
        st.markdown(f"🕒**工作经验**：0年")
        st.markdown(f"💰**期望薪资**：{expect_salary[0]}K - {expect_salary[1]}K")
    
    #st.markdown('***')
    st.markdown('<hr style="border: none; border-top: 2px solid #3498db;"/>', unsafe_allow_html=True)
    
    # 求职意向/个人能力/证书 预览
    st.markdown("### 求职意向", unsafe_allow_html=True)
    st.markdown(f"**💼意向岗位**：{job_intention}")
    st.markdown(f"**🏛️意向城市**：{', '.join(work_city) if work_city else '未填写'}")
    st.markdown('<hr style="border: none; border-top: 2px solid #3498db;"/>', unsafe_allow_html=True)
    #st.markdown('***')
    st.markdown("### 个人能力", unsafe_allow_html=True)
    st.markdown(f"**🧰专业技能**：{', '.join(skills) if skills else '未填写'}")
    st.markdown(f"**🔠英语水平**：{english_level}")
    st.markdown(f"**📋自我评价**：{self_evaluation if self_evaluation else '未填写'}")
    st.markdown('<hr style="border: none; border-top: 2px solid #3498db;"/>', unsafe_allow_html=True)
    #st.markdown('***')
    st.markdown("### 证书信息", unsafe_allow_html=True)
    if certificates:
        for cert in certificates:
            st.markdown(f"• {cert}")
    else:
        st.markdown("**📄持有证书**：未填写")

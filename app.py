# ! البورتفوليو الشخصي التفاعلي لإسلام أسامة قطب (ثنائي اللغة عربي/إنجليزي مع دعم RTL و LTR وصورة شخصية)
from __future__ import annotations  # تفعيل أنواع البيانات الحديثة (Type Hints)

import json  # استيراد مكتبة json لقراءة ملف البيانات data.json
from pathlib import Path  # استيراد Path للتعامل مع مسار الملفات بأمان على كل الأنظمة
import streamlit as st  # استيراد مكتبة Streamlit لبناء واجهة الويب

BASE_DIR = Path(__file__).resolve().parent  # تحديد المجلد الرئيسي للمشروع بجانب ملف app.py
DATA_PATH = BASE_DIR / "data.json"  # تثبيت مسار ملف البيانات data.json
PROFILE_IMAGE_PATH = BASE_DIR / "assets" / "profile.jpg"  # تثبيت مسار الصورة الشخصية داخل فولدر assets

st.set_page_config(  # ضبط إعدادات صفحة المتصفح الأساسية
    page_title="Islam Osama Kotb | Portfolio",  # عنوان التاب في المتصفح
    page_icon="💼",  # الأيقونة الظاهرة بجانب اسم التاب
    layout="wide",  # استخدام العرض الكامل للشاشة لإظهار الكروت بشكل مريح
)  # إغلاق إعدادات الصفحة

with open(DATA_PATH, mode="r", encoding="utf-8") as file:  # فتح ملف data.json بترميز UTF-8 لدعم اللغة العربية
    data = json.load(file)  # تحميل كل البيانات داخل قاموس بايثون

lang_choice = st.sidebar.radio(  # إنشاء زر تبديل اللغة في القائمة الجانبية
    "Language / اللغة",  # عنوان زر التبديل
    options=["English", "العربية"],  # اللغتين المتاحتين
    horizontal=True,  # عرض الاختيارين أفقياً بجانب بعضهما
)  # إغلاق زر تبديل اللغة
is_ar = lang_choice == "العربية"  # متغير منطقي يحدد هل اللغة الحالية هي العربية

if is_ar:  # لو المستخدم اختار اللغة العربية
    st.markdown(  # حقن CSS بسيط لتفعيل اتجاه اليمين لليسار (RTL)
        """
        <style>
        .main .block-container { direction: rtl; text-align: right; }
        </style>
        """,  # ضبط اتجاه النص والمحاذاة لليمين
        unsafe_allow_html=True,  # السماح بتطبيق كود CSS داخل الصفحة
    )  # إغلاق حقن الـ CSS

profile = data["profile"]  # اختصار للوصول لبيانات الملف الشخصي
contact = profile["contact"]  # اختصار للوصول لبيانات التواصل

labels = {  # قاموس نصوص العناوين والأزرار باللغتين لتوحيد العرض
    "about": "01 – نبذة عني" if is_ar else "01 – About Me",  # عنوان قسم نبذة عني
    "exp": "02 – الخبرة المهنية والتدريب" if is_ar else "02 – Experience & Training",  # عنوان قسم الخبرات والتدريب
    "edu": "03 – التعليم والشهادات" if is_ar else "03 – Education & Certifications",  # عنوان قسم التعليم
    "skills": "04 – المهارات التقنية" if is_ar else "04 – Technical Skills",  # عنوان قسم المهارات
    "projects": "05 – معرض المشاريع" if is_ar else "05 – Projects Portfolio",  # عنوان قسم المشاريع
    "contact": "06 – تواصل معي" if is_ar else "06 – Contact",  # عنوان قسم التواصل
    "live": "🚀 تجربة لايف" if is_ar else "🚀 Live Demo",  # نص زر التجربة المباشرة
    "code": "💻 الكود (GitHub)" if is_ar else "💻 GitHub Repo",  # نص زر الكود
}  # إغلاق قاموس العناوين

# رأس الصفحة (Hero Section): الاسم والسطر التعريفي في جهة، والصورة الشخصية في الجهة المقابلة
hero_text_col, hero_img_col = st.columns([3, 1], vertical_alignment="center")  # تقسيم رأس الصفحة لعمودين: نص أعرض (3) وصورة أصغر (1) مع محاذاة رأسية في المنتصف
with hero_text_col:  # العمود الأول: الاسم والسطر التعريفي
    st.title(profile["name_ar"] if is_ar else profile["name_en"])  # عرض الاسم حسب اللغة المختارة
    st.subheader(profile["headline_ar"] if is_ar else profile["headline_en"])  # عرض السطر التعريفي تحت الاسم
with hero_img_col:  # العمود الثاني: الصورة الشخصية في الجهة المقابلة
    if PROFILE_IMAGE_PATH.exists():  # التحقق إن ملف profile.jpg موجود فعلاً عشان التطبيق ما يطلعش خطأ لو اتمسح
        st.image(str(PROFILE_IMAGE_PATH), width=180)  # عرض الصورة بعرض مناسب ومتناسق (180 بكسل)
st.divider()  # خط فاصل أفقي أنيق

# 01 - About Me
st.header(labels["about"])  # عرض عنوان قسم نبذة عني
st.write(profile["about_ar"] if is_ar else profile["about_en"])  # عرض نص النبذة الشخصية

# 02 - Experience & Training
st.header(labels["exp"])  # عرض عنوان قسم الخبرة والتدريب
for exp in data["experience"]:  # المرور على كل خبرة مسجلة في data.json
    with st.container(border=True):  # وضع كل خبرة داخل كارت بإطار أنيق
        role = exp["role_ar"] if is_ar else exp["role_en"]  # المسمى الوظيفي
        org = exp["org_ar"] if is_ar else exp["org_en"]  # اسم الجهة
        period = exp["period_ar"] if is_ar else exp["period_en"]  # المدة
        desc = exp["desc_ar"] if is_ar else exp["desc_en"]  # الوصف
        st.markdown(f"**{role}** — {org} (`{period}`)")  # عرض السطر الرئيسي للخبرة
        st.write(desc)  # عرض وصف المهام والإنجازات

# 03 - Education & Certifications
st.header(labels["edu"])  # عرض عنوان قسم التعليم والشهادات
for edu in data["education"]:  # المرور على كل شهادة أو دبلومة
    title = edu["title_ar"] if is_ar else edu["title_en"]  # اسم الشهادة
    org = edu["org_ar"] if is_ar else edu["org_en"]  # الجهة المانحة
    year = edu["year_ar"] if is_ar else edu["year_en"]  # السنة أو الحالة
    st.markdown(f"- **{title}** — {org} (`{year}`)")  # عرض الشهادة كنقطة منظمة

# 04 - Technical Skills
st.header(labels["skills"])  # عرض عنوان قسم المهارات
skill_cols = st.columns(4)  # تقسيم المهارات على 4 أعمدة لتظهر بشكل منظم
for idx, skill in enumerate(data["skills"]):  # المرور على قائمة المهارات مع الترقيم
    skill_cols[idx % 4].info(skill)  # توزيع المهارات بالتساوي داخل الأعمدة الأربعة

# 05 - Projects Portfolio
st.header(labels["projects"])  # عرض عنوان قسم المشاريع
proj_cols = st.columns(2)  # عرض المشاريع في عمودين (كارتين في كل صف)
for idx, proj in enumerate(data["projects"]):  # المرور على كل مشروع
    with proj_cols[idx % 2]:  # اختيار العمود المناسب بالتبادل
        with st.container(border=True):  # وضع كل مشروع داخل كارت مستقل
            st.markdown(f"### {proj['title_ar'] if is_ar else proj['title_en']}")  # عنوان المشروع
            st.write(proj["desc_ar"] if is_ar else proj["desc_en"])  # وصف المشروع
            st.caption(" • ".join(proj["tools"]))  # عرض الأدوات المستخدمة أسفل الوصف
            btn_cols = st.columns(2)  # عمودين لأزرار الروابط
            if proj["live_url"]:  # لو المشروع ليه رابط Live Demo
                btn_cols[0].link_button(labels["live"], proj["live_url"], use_container_width=True)  # زر يفتح الرابط اللايف
            if proj["github_url"]:  # لو المشروع ليه رابط GitHub
                btn_cols[1].link_button(labels["code"], proj["github_url"], use_container_width=True)  # زر يفتح ريبو الكود

# 06 - Contact
st.divider()  # خط فاصل قبل قسم التواصل
st.header(labels["contact"])  # عرض عنوان قسم التواصل
c1, c2, c3, c4 = st.columns(4)  # 4 أعمدة لروابط التواصل السريعة
c1.markdown(f"**Email:**\n{contact['email']}")  # عرض البريد الإلكتروني
c2.markdown(f"**WhatsApp:**\n{' / '.join(contact['whatsapp'])}")  # عرض أرقام الواتساب
c3.link_button("LinkedIn", contact["linkedin"], use_container_width=True)  # زر لينكدإن
c4.link_button("GitHub", contact["github"], use_container_width=True)  # زر جيت هب
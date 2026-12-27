# ! البورتفوليو الشخصي التفاعلي لإسلام أسامة قطب (ثنائي اللغة عربي/إنجليزي مع دعم RTL و LTR وصورة شخصية ومعاينة داشبورد Power BI)
from __future__ import annotations  # تفعيل أنواع البيانات الحديثة (Type Hints)

import io  # للتعامل مع تدفق البيانات (Bytes) عند تحويل صفحات الـ PDF لصور
import json  # استيراد مكتبة json لقراءة ملف البيانات data.json
from pathlib import Path  # استيراد Path للتعامل مع مسار الملفات بأمان على كل الأنظمة

import fitz  # مكتبة PyMuPDF لتحويل صفحات الـ PDF إلى صور عالية الجودة
from PIL import Image  # مكتبة Pillow للتعامل مع الصور الناتجة من الـ PDF
import streamlit as st  # استيراد مكتبة Streamlit لبناء واجهة الويب

BASE_DIR = Path(__file__).resolve().parent  # تحديد المجلد الرئيسي للمشروع بجانب ملف app.py
DATA_PATH = BASE_DIR / "data.json"  # تثبيت مسار ملف البيانات data.json
PROFILE_IMAGE_PATH = BASE_DIR / "assets" / "profile.jpg"  # تثبيت مسار الصورة الشخصية داخل فولدر assets
OLIST_DASH_PDF = BASE_DIR / "assets" / "olist.pdf"  # مسار ملف داشبورد Olist (3 صفحات)
OLIST_DOCS_PDF = BASE_DIR / "assets" / "Olist_Ecommerce_Technical_Documentation_EN.pdf"  # مسار ملف التوثيق الكامل (24 صفحة)

st.set_page_config(  # ضبط إعدادات صفحة المتصفح الأساسية
    page_title="Islam Osama Kotb | Portfolio",  # عنوان التاب في المتصفح
    page_icon="💼",  # الأيقونة الظاهرة بجانب اسم التاب
    layout="wide",  # استخدام العرض الكامل للشاشة لإظهار الكروت بشكل مريح
)  # إغلاق إعدادات الصفحة


# ! دالة لتحويل صفحات الـ PDF لصور مع Cache لتسريع الموقع وعدم إعادة المعالجة في كل ضغطة زر
@st.cache_data
def load_pdf_as_images(pdf_path: str, dpi: int = 150) -> list[Image.Image]:
    doc = fitz.open(pdf_path)  # فتح ملف الـ PDF
    images: list[Image.Image] = []  # قائمة لتخزين الصور المحولة
    for page in doc:  # المرور على كل صفحة في الملف
        pix = page.get_pixmap(dpi=dpi)  # تحويل الصفحة لصورة بدقة 150 DPI
        img = Image.open(io.BytesIO(pix.tobytes("png")))  # قراءة الصورة بصيغة PNG في الذاكرة
        images.append(img)  # إضافة الصورة للقائمة
    doc.close()  # إغلاق الملف لتحرير الذاكرة
    return images  # إرجاع قائمة الصور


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
    "olist_sec": "📊 مشروع تحليل بيانات منصة Olist (معاينة الداشبورد والتوثيق)" if is_ar else "📊 Olist E-Commerce Analytics (Dashboard Preview & Docs)",  # عنوان قسم معاينة Olist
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

# 05.1 - Olist Dashboard Interactive Preview & Technical Docs
st.divider()  # خط فاصل قبل قسم معاينة داشبورد Olist
st.subheader(labels["olist_sec"])  # عرض عنوان قسم Olist
st.caption("Python ETL • Power Query • Snowflake Schema • DAX • Power BI")  # الأدوات المستخدمة في المشروع

tab_labels = (  # عناوين التابات حسب اللغة
    ["📊 شرائح الداشبورد", "💡 أهم الاستنتاجات والتوصيات", "📘 التوثيق الفني الكامل"]
    if is_ar
    else ["📊 Dashboard Slides", "💡 Key Insights & Recommendations", "📘 Full Technical Docs"]
)
tab1, tab2, tab3 = st.tabs(tab_labels)  # إنشاء 3 تابات منظمة

# ================= TAB 1: DASHBOARD SLIDES =================
with tab1:
    if OLIST_DASH_PDF.exists():  # التحقق إن ملف olist.pdf موجود داخل assets
        dash_slides = load_pdf_as_images(str(OLIST_DASH_PDF))  # تحويل الـ 3 صفحات لصور مع Cache
        dash_titles = (  # عناوين الشرائح حسب اللغة
            [
                "1. ملخص المبيعات والأداء",
                "2. اللوجستيات والشحن والتقييمات",
                "3. مبيعات الفئات وتكلفة الشحن",
            ]
            if is_ar
            else [
                "1. Sales & Performance Overview",
                "2. Logistics, Delivery & Review Analysis",
                "3. Category Sales & Freight Burden",
            ]
        )

        if "olist_slide" not in st.session_state:  # حفظ رقم الشريحة الحالية في الجلسة
            st.session_state.olist_slide = 0

        nav1, nav2, nav3 = st.columns([1, 3, 1])  # أعمدة أزرار التنقل وعنوان الشريحة
        with nav1:
            prev_text = "⬅️ السابق" if is_ar else "⬅️ Previous"
            if st.button(prev_text, key="prev_dash", use_container_width=True, disabled=(st.session_state.olist_slide == 0)):
                st.session_state.olist_slide -= 1  # الرجوع للشريحة السابقة
                st.rerun()
        with nav2:
            cur_idx = st.session_state.olist_slide
            st.markdown(
                f"<h5 style='text-align: center;'>{dash_titles[cur_idx]} ({cur_idx + 1}/{len(dash_slides)})</h5>",
                unsafe_allow_html=True,
            )
        with nav3:
            next_text = "التالي ➡️" if is_ar else "Next ➡️"
            if st.button(next_text, key="next_dash", use_container_width=True, disabled=(st.session_state.olist_slide == len(dash_slides) - 1)):
                st.session_state.olist_slide += 1  # الانتقال للشريحة التالية
                st.rerun()

        st.image(dash_slides[st.session_state.olist_slide], use_container_width=True)  # عرض الشريحة الحالية بعرض الشاشة

        with open(OLIST_DASH_PDF, "rb") as f:  # زر تحميل ملف الـ PDF الأصلي
            st.download_button(
                label="📥 تحميل الداشبورد PDF" if is_ar else "📥 Download Dashboard PDF",
                data=f,
                file_name="Olist_Dashboard.pdf",
                mime="application/pdf",
            )
    else:
        st.warning("ملف olist.pdf غير موجود داخل مجلد assets." if is_ar else "olist.pdf not found in assets folder.")

# ================= TAB 2: EXECUTIVE INSIGHTS =================
with tab2:
    if is_ar:
        st.markdown("### 1. أهم الاستنتاجات التنفيذية (Key Executive Insights)")
        st.markdown("""
        * **أزمة الاحتفاظ بالعملاء (Retention Crisis):** من أصل **96.10 ألف** عميل فريد، اشترى **3.00 آلاف** عميل فقط أكثر من مرة — أي بنسبة احتفاظ **3.12%** فقط (ومعدل فقدان **96.88%**)، مما يرفع تكلفة الاستحواذ على العملاء الجدد.
        * **عبء تكلفة الشحن:** يصل متوسط عبء الشحن للطلب الواحد إلى **32.09%** من سعر المنتج، ما يشكل عائقاً مباشراً أمام إتمام الشراء وتكرار الطلبات خصوصاً في المناطق البعيدة.
        * **التزام البائعين مقابل تأخير شركات الشحن:** يلتزم البائعون بمواعيد التجهيز بنسبة **90.65%** (متوسط ~3 أيام)، بينما تأتي التأخيرات الكبيرة من شركات الشحن وتصل إلى **29.02 يوماً (RR)** و**26.54 يوماً (AP)** مقارنة بـ **11.60 يوماً (MG)**.
        * **تأثير التأخير على التقييم:** يهبط متوسط التقييم من **4.29 / 5** للطلبات المسلمة في موعدها إلى **2.57 / 5** للطلبات المتأخرة، وأقل من **3.7 نجمة** في الولايات التي يتجاوز فيها التوصيل 20–30 يوماً.
        """)
        st.markdown("### 2. التوصيات العملية لصناع القرار")
        st.markdown("""
        1. **إنشاء مراكز توزيع إقليمية:** التوسع خارج ساو باولو بإنشاء مراكز فرز في الشمال والشمال الشرقي (مثل سلفادور BA وفورتاليزا CE) لخفض زمن التوصيل بأكثر من **60%**.
        2. **تنويع شركات الشحن والتعاقد مع 3PLs محلية:** تقليل الاعتماد الكلي على البريد الوطني (Correios) في المسافات الطويلة عبر شركاء لوجستيين متخصصين للولايات البعيدة (AM, RR, AP).
        3. **تطوير خوارزميات مواعيد التسليم والتنبيه المبكر:** ضبط التاريخ المتوقع للتوصيل وفق الواقع الإقليمي وإرسال تنبيهات آلية للطلبات المعرضة للتأخير.
        4. **تسعير مرن للشحن وباقات المنتجات (Bundling):** تجميع المنتجات لتوزيع تكلفة الشحن الثابتة، والتفاوض على أسعار الفئات الضخمة (*Utilidades_Domesticas* بمتوسط **24.84 BRL**).
        5. **جاهزية المواسم والشحن ذي الأولوية:** رفع السعة اللوجستية قبل ذروة نوفمبر (Black Friday) وتخصيص مسارات شحن سريعة للفئات الأعلى ربحية والحساسة للوقت (*Watches & Gifts* و *Health & Beauty*).
        """)
    else:
        st.markdown("### 1. Key Executive Insights")
        st.markdown("""
        * **Customer Retention Crisis & LTV Erosion:** Only **3.00K** out of **96.10K** unique customers placed repeat orders — a **3.12%** retention rate (**96.88% churn**), draining Customer Acquisition Cost (CAC) budgets.
        * **Freight Burden Disparity:** Average order-level freight burden reaches **32.09%** of product price, acting as a major barrier to checkout completion and repeat orders (especially for low-ticket items and remote regions).
        * **Merchant Discipline vs. Carrier Bottleneck:** Sellers maintain **90.65%** SLA compliance (**9.35%** late dispatch) with a steady **~3-day** processing window nationwide. Carrier transit drives delays up to **29.02 days (RR)**, **26.54 days (AP)**, and **24.03 days (AL)** vs. **11.60 days (MG)**.
        * **Delivery Drives CSAT:** Average review scores plunge from **4.29 / 5** (on-time orders) to **2.57 / 5** (delayed orders), dropping below **3.7 stars** in states with 20–30+ day delivery windows.
        """)
        st.markdown("### 2. Actionable Strategic Recommendations")
        st.markdown("""
        1. **Establish Regional Fulfillment Hubs:** Move beyond centralized São Paulo shipping by adding hubs in Northern/Northeastern cities (e.g., Salvador BA, Fortaleza CE) to cut long-haul transit times by over **60%**.
        2. **Carrier Diversification & Local 3PLs:** Reduce single-carrier reliance on Correios for long-haul routes by partnering with specialized regional 3PLs for remote states (AM, RR, AP).
        3. **Dynamic Delivery SLA & Early-Warning Alerts:** Recalibrate estimated delivery dates to match realistic regional transit times and deploy automated alerts for at-risk shipments.
        4. **Dynamic Freight Pricing & Product Bundling:** Bundle products to amortize fixed shipping costs, renegotiate rates for bulky housewares (*Utilidades_Domesticas* at **24.84 BRL**), and offer targeted shipping subsidies.
        5. **Peak Season Capacity & Priority Shipping:** Scale warehouse/carrier capacity ahead of the November Black Friday surge and launch priority lanes for high-revenue, time-sensitive categories (*Watches & Gifts*, *Health & Beauty*).
        """)

# ================= TAB 3: FULL TECHNICAL DOCS =================
with tab3:
    if is_ar:
        st.markdown("""
        يحتوي هذا **التوثيق الفني والتجاري الكامل (24 صفحة)** على:
        * **القسم 1:** وثيقة متطلبات العميل (CRS) ومؤشرات الأداء (KPIs)
        * **القسم 2:** نظرة عامة على البيانات وقاموس البيانات الكامل (9 جداول)
        * **القسم 3:** استراتيجية تنظيف ومعالجة البيانات بـ Python ETL
        * **القسم 4:** هندسة Power Query وبنية نموذج البيانات (Snowflake Schema)
        * **القسم 5:** معادلات DAX ومقاييس Time Intelligence
        * **القسم 6–7:** التحليل المرئي، الاستنتاجات التنفيذية والتوصيات
        """)
    else:
        st.markdown("""
        This **24-page comprehensive documentation** covers:
        * **Section 1:** Customer Requirements Specification (CRS) & KPIs
        * **Section 2:** Dataset Overview & Full Data Dictionary (9 tables)
        * **Section 3:** Python ETL Cleansing & Preprocessing Strategy
        * **Section 4:** Power Query Engineering & Snowflake Schema Architecture
        * **Section 5:** DAX Measures & Time Intelligence Formulas
        * **Section 6–7:** Visual Analysis, Executive Insights & Recommendations
        """)

    if OLIST_DOCS_PDF.exists():  # التحقق إن ملف التوثيق موجود قبل عرض زر التحميل
        with open(OLIST_DOCS_PDF, "rb") as f:
            st.download_button(
                label="📥 تحميل التوثيق الفني الكامل (24 صفحة PDF)" if is_ar else "📥 Download Full Technical Documentation (24 Pages PDF)",
                data=f,
                file_name="Olist_Ecommerce_Technical_Documentation_EN.pdf",
                mime="application/pdf",
                type="primary",
            )
    else:
        st.warning("ملف التوثيق الفني غير موجود داخل مجلد assets." if is_ar else "Technical documentation PDF not found in assets folder.")

# 06 - Contact
st.divider()  # خط فاصل قبل قسم التواصل
st.header(labels["contact"])  # عرض عنوان قسم التواصل
c1, c2, c3, c4 = st.columns(4)  # 4 أعمدة لروابط التواصل السريعة
c1.markdown(f"**Email:**\n{contact['email']}")  # عرض البريد الإلكتروني
c2.markdown(f"**WhatsApp:**\n{' / '.join(contact['whatsapp'])}")  # عرض أرقام الواتساب
c3.link_button("LinkedIn", contact["linkedin"], use_container_width=True)  # زر لينكدإن
c4.link_button("GitHub", contact["github"], use_container_width=True)  # زر جيت هب
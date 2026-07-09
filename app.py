import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="Employee Salary Dashboard",
    page_icon="💰",
    layout="wide"
)


# =====================================
# LOAD DATA
# =====================================
df = pd.read_csv("employee_salary_dataset.csv")

# =====================================
# TITLE
# =====================================
st.title("💰 Employee Salary Analytics Dashboard")
st.markdown("### Employee Salary Analysis using Streamlit")

st.markdown("""
## Loyiha haqida

Ushbu loyiha Streamlit platformasida ishlab chiqilgan bo'lib,
xodimlarning maoshlarini tahlil qilish va vizualizatsiya qilish uchun mo'ljallangan.

Dashboard yordamida:
- Xodimlar ma'lumotlarini ko'rish
- Bo'limlar bo'yicha maoshlarni tahlil qilish
- Tajriba va ta'lim darajasining maoshga ta'sirini baholash
- Eng yuqori maosh oluvchi xodimlarni aniqlash
- Statistik hisobotlarni shakllantirish

imkoniyati mavjud.
""")
# =====================================
# SIDEBAR FILTERS
# =====================================
st.sidebar.header("Filters")

department = st.sidebar.multiselect(
    "Department",
    df["Department"].unique(),
    default=df["Department"].unique()
)

gender = st.sidebar.multiselect(
    "Gender",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

city = st.sidebar.multiselect(
    "City",
    df["City"].unique(),
    default=df["City"].unique()
)

filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Gender"].isin(gender)) &
    (df["City"].isin(city))
]
st.info("""
Jadvalda barcha xodimlarning asosiy ma'lumotlari keltirilgan.
Foydalanuvchi bo'lim, jins va shahar bo'yicha filtrlash orqali
kerakli ma'lumotlarni ko'rishi mumkin.
""")
# =====================================
# KPI SECTION
# =====================================
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Employees",
    len(filtered_df)
)

col2.metric(
    "Average Salary",
    f"${filtered_df['Monthly_Salary'].mean():,.0f}"
)

col3.metric(
    "Highest Salary",
    f"${filtered_df['Monthly_Salary'].max():,.0f}"
)

col4.metric(
    "Lowest Salary",
    f"${filtered_df['Monthly_Salary'].min():,.0f}"
)

st.divider()

st.info("""
Bu bo'lim korxonadagi umumiy xodimlar soni, o'rtacha maosh,
eng yuqori va eng past maoshlarni ko'rsatadi.
Bu ko'rsatkichlar tashkilotdagi maoshlar holatini tez baholash imkonini beradi.
""")
# =====================================
# DATA TABLE
# =====================================
st.subheader("📋 Employee Data")

st.dataframe(
    filtered_df,
    width="stretch"
)
st.info("""
Jadvalda barcha xodimlarning asosiy ma'lumotlari keltirilgan.
Foydalanuvchi bo'lim, jins va shahar bo'yicha filtrlash orqali
kerakli ma'lumotlarni ko'rishi mumkin.
""")
# =====================================
# BAR CHART
# =====================================
st.subheader("🏢 Average Salary by Department")

dept_salary = (
    filtered_df
    .groupby("Department")["Monthly_Salary"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))

dept_salary.plot(
    kind="bar",
    ax=ax
)

ax.set_ylabel("Average Salary")
ax.set_xlabel("Department")

st.pyplot(fig)
st.info("""
Ushbu grafik bo'limlar kesimida o'rtacha maoshlarni taqqoslaydi.
Grafik orqali qaysi bo'lim xodimlariga ko'proq maosh to'lanayotgani
va qaysi bo'limlarda maoshlar nisbatan past ekanligini aniqlash mumkin.
""")
# =====================================
# PIE CHART
# =====================================
st.subheader("🥧 Employee Distribution by Department")

dept_count = filtered_df["Department"].value_counts()

fig2, ax2 = plt.subplots(figsize=(8, 8))

ax2.pie(
    dept_count,
    labels=dept_count.index,
    autopct="%1.1f%%"
)

st.pyplot(fig2)

st.info("""
Pie chart xodimlarning bo'limlar bo'yicha taqsimotini ko'rsatadi.
Har bir sektor ma'lum bo'limdagi xodimlar ulushini ifodalaydi.
""")
# =====================================
# EXPERIENCE VS SALARY
# =====================================
st.subheader("📈 Experience vs Salary")

fig3, ax3 = plt.subplots(figsize=(10, 5))

ax3.scatter(
    filtered_df["Experience_Years"],
    filtered_df["Monthly_Salary"]
)

ax3.set_xlabel("Experience Years")
ax3.set_ylabel("Monthly Salary")

st.pyplot(fig3)
st.info("""
Ushbu grafik ish tajribasi va maosh o'rtasidagi bog'liqlikni ko'rsatadi.
Tajriba ortishi bilan maosh qanday o'zgarishini kuzatish mumkin.
""")
# =====================================
# EDUCATION ANALYSIS
# =====================================
st.subheader("🎓 Salary by Education Level")

edu_salary = (
    filtered_df
    .groupby("Education_Level")["Monthly_Salary"]
    .mean()
    .sort_values(ascending=False)
)

fig4, ax4 = plt.subplots(figsize=(10, 5))

edu_salary.plot(
    kind="bar",
    ax=ax4
)

ax4.set_ylabel("Average Salary")

st.pyplot(fig4)
st.info("""
Grafik ta'lim darajasining maoshga ta'sirini aks ettiradi.
Turli ta'lim darajalariga ega xodimlarning o'rtacha maoshlari taqqoslanadi.
""")
# =====================================
# TOP 10 HIGHEST PAID EMPLOYEES
# =====================================
st.subheader("🏆 Top 10 Highest Paid Employees")

top10 = (
    filtered_df
    .sort_values(
        by="Monthly_Salary",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top10[
        [
            "Name",
            "Department",
            "Education_Level",
            "Experience_Years",
            "Monthly_Salary"
        ]
    ],
    width="stretch"
)
st.info("""
Jadvalda eng yuqori maosh oluvchi 10 nafar xodim ko'rsatilgan.
Bu ma'lumotlar yuqori daromadga ega mutaxassislarni aniqlash imkonini beradi.
""")
# =====================================
# DEPARTMENT SUMMARY
# =====================================
st.subheader("📑 Department Summary")

summary = (
    filtered_df
    .groupby("Department")["Monthly_Salary"]
    .agg(
        Employee_Count="count",
        Average_Salary="mean",
        Maximum_Salary="max",
        Minimum_Salary="min"
    )
)

st.dataframe(summary, width="stretch")
st.info("""
Ushbu jadval har bir bo'lim bo'yicha umumlashtirilgan statistikani taqdim etadi.
Xodimlar soni, o'rtacha, maksimal va minimal maoshlar hisoblangan.
""")
# =====================================
# DOWNLOAD BUTTON
# =====================================
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_employee_data.csv",
    mime="text/csv"
)

# =====================================
# FOOTER
# =====================================
st.divider()

st.markdown("""
### 👩‍💻 Loyiha tayyorladi

- Jasmina Hayitmurodova


**Employee Salary Analytics Dashboard**
""")

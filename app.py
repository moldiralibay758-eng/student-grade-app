
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Budget",
    page_icon="💰",
    layout="wide"
)

# Дизайн
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #DCE6F5, #EAF0F8, #D5E2F2);
}

h1 {
    color: #172F50;
    text-align: center;
    font-weight: bold;
}

h2, h3 {
    color: #243B64;
}

p, label {
    color: #263B57;
}

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(30,60,100,0.12);
}

div.stButton > button {
    background-color: #315B91;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #1E416D;
    color: white;
}

div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {
    background-color: white;
    color: #172F50;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)

# Басты бет
st.title("💰 SMART BUDGET")
st.markdown(
    "<h3 style='text-align:center;'>Жеке қаржыны басқару жүйесі</h3>",
    unsafe_allow_html=True
)

st.write("Кірістеріңіз бен шығындарыңызды бақылап, ақша жинауды жоспарлаңыз.")
st.divider()

# Пайдаланушы
st.subheader("👤 Пайдаланушы туралы")
name = st.text_input("Атыңызды енгізіңіз")

# Табыс
st.subheader("💵 Айлық табыс")
income = st.number_input(
    "Жалпы табыс (₸)",
    min_value=0,
    value=250000,
    step=5000
)

# Шығындар
st.subheader("🛒 Айлық шығындар")

col1, col2 = st.columns(2)

with col1:
    food = st.number_input("🍔 Тамақтану (₸)", min_value=0, value=80000, step=5000)
    transport = st.number_input("🚌 Көлік (₸)", min_value=0, value=20000, step=5000)
    shopping = st.number_input("🛍️ Сауда (₸)", min_value=0, value=30000, step=5000)

with col2:
    utilities = st.number_input("🏠 Коммуналдық төлемдер (₸)", min_value=0, value=20000, step=5000)
    entertainment = st.number_input("🎬 Демалыс (₸)", min_value=0, value=15000, step=5000)
    other = st.number_input("📦 Басқа шығындар (₸)", min_value=0, value=10000, step=5000)

# Жинақ мақсаты
st.subheader("🎯 Жинақ мақсаты")

goal = st.number_input(
    "Қанша ақша жинағыңыз келеді? (₸)",
    min_value=0,
    value=100000,
    step=10000
)

# Есептеу
if st.button("📊 Бюджетті есептеу", use_container_width=True):

    if not name.strip():
        st.warning("Атыңызды енгізіңіз!")

    elif income <= 0:
        st.warning("Табыс сомасын енгізіңіз!")

    else:
        expenses = {
            "Тамақтану": food,
            "Көлік": transport,
            "Сауда": shopping,
            "Коммуналдық төлемдер": utilities,
            "Демалыс": entertainment,
            "Басқа": other
        }

        total_expense = sum(expenses.values())
        balance = income - total_expense

        savings_percent = balance / income * 100
        expense_percent = total_expense / income * 100

        st.divider()
        st.header(f"📋 {name}, сіздің қаржылық есебіңіз")

        # Көрсеткіштер
        c1, c2, c3 = st.columns(3)

        c1.metric("💵 Жалпы табыс", f"{income:,.0f} ₸")
        c2.metric("🛒 Жалпы шығын", f"{total_expense:,.0f} ₸")
        c3.metric(
            "💰 Қалған қаражат",
            f"{balance:,.0f} ₸",
            f"{savings_percent:.1f}%"
        )

        # Диаграмма
        st.subheader("📊 Шығындар диаграммасы")

        chart_data = pd.DataFrame({
            "Санат": list(expenses.keys()),
            "Сома": list(expenses.values())
        })

        chart_data = chart_data[chart_data["Сома"] > 0]

        if not chart_data.empty:
            st.bar_chart(
                chart_data,
                x="Санат",
                y="Сома",
                color="#315B91"
            )

        # Қаржылық жағдай
        st.subheader("📈 Қаржылық жағдай")

        if balance < 0:
            st.error(
                f"Шығындарыңыз табыстан {abs(balance):,.0f} ₸ артық!"
            )
        elif savings_percent >= 30:
            st.success("Керемет! Сіз табысыңыздың 30%-дан астамын жинайсыз!")
        elif savings_percent >= 10:
            st.info("Жақсы нәтиже! Жинақ көлемін арттыруға болады.")
        else:
            st.warning("Шығындарды азайтып, жинақты көбейту ұсынылады.")

        # Жинақ мақсаты
        st.subheader("🎯 Жинақ мақсатына жету")

        if goal > 0 and balance > 0:
            months = goal / balance
            st.write(f"Мақсатқа жету үшін шамамен {months:.1f} ай қажет.")
            st.progress(min(balance / goal, 1.0))

        elif goal > 0:
            st.write("Жинақ жасау үшін алдымен бос қаражат қалыптастырыңыз.")

        # Кеңестер
        st.subheader("💡 Қаржылық кеңестер")

        if expense_percent > 80:
            st.warning("Шығындарыңыз жоғары. Қажетсіз сатып алуларды азайтыңыз.")
        else:
            st.success("Шығындарыңызды бақылауды жалғастырыңыз!")

        st.write("📌 Ақша жинау үшін ай сайын табыстың кемінде 10%-ын бөліп отырыңыз.")

        # Толық шығындар
        with st.expander("📂 Барлық шығындарды көру"):
            for category, amount in expenses.items():
                st.write(f"**{category}:** {amount:,.0f} ₸")

        st.caption("Smart Budget © 2026 | Жеке қаржыны басқару жүйесі")

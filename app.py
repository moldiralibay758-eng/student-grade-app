import streamlit as st

st.set_page_config(
    page_title="Жеке бюджет калькуляторы",
    page_icon="💰"
)

st.title("Айлық бюджет және жинақ калькуляторы")
st.write("Айлық табысыңыз бен негізгі шығындарыңызды енгізіңіз.")

user_name = st.text_input("Атыңыз")
income = st.number_input("Айлық табыс (теңге)", min_value=0, value=250000, step=5000)
food_expense = st.number_input("Тамақ және күнделікті шығындар (теңге)", min_value=0, value=80000, step=5000)
transport_expense = st.number_input("Көлік және байланыс шығындары (теңге)", min_value=0, value=30000, step=5000)
other_expense = st.number_input("Басқа шығындар (теңге)", min_value=0, value=40000, step=5000)

if st.button("Бюджетті есептеу"):
    if user_name.strip() == "":
        st.warning("Атыңызды енгізіңіз.")
    elif income == 0:
        st.warning("Айлық табыс сомасын енгізіңіз.")
    else:
        total_expense = food_expense + transport_expense + other_expense
        balance = income - total_expense
        savings_percent = (balance / income) * 100

        st.subheader(f"Қаржылық есеп: {user_name}")
        st.metric("Қалған қаражат (жинақ)", f"{balance:,.0f} ₸", f"{savings_percent:.1f}% табыстан")

        if savings_percent >= 30:
            st.success("Керемет! Табысыңыздың 30%-дан астамын жинақтай аласыз.")
        elif savings_percent >= 10:
            st.info("Жақсы нәтиже! Тұрақты қаржылық қор жинауға мүмкіндік бар.")
        elif balance >= 0:
            st.warning("Қалдық өте аз. Шығындарды оңтайландыру ұсынылады.")
        else:
            st.error(f"Шығын табыстан {abs(balance):,.0f} ₸ артық! Бюджетті қайта қараңыз.")

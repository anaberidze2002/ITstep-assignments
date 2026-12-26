import streamlit as st

if "students" not in st.session_state:
    st.session_state.students = []

st.sidebar.title("ნავიგაცია")
page = st.sidebar.radio(
    "აირჩიეთ გვერდი:",
    [
        "🏠 მთავარი",
        "➕ სტუდენტის დამატება",
        "📋 სტუდენტების სია",
        "📊 სტატისტიკა",
    ],
)

if page == "🏠 მთავარი":
    st.title("სტუდენტების მართვის სისტემა")
    st.markdown(
        "ეს აპლიკაცია განკუთვნილია სტუდენტების მონაცემების დასამატებლად, სანახავად და სტატისტიკის გასაანალიზებლად."
    )

    students = st.session_state.students
    total_students = len(students)

    if total_students > 0:
        scores = [s["შეფასება"] for s in students]
        avg_score = round(sum(scores) / total_students, 2)
        max_score = max(scores)
    else:
        avg_score = 0
        max_score = 0

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("სტუდენტების რაოდენობა", total_students)
    with col2:
        st.metric("სტუდენტების საშუალო ქულა", avg_score)
    with col3:
        st.metric("საუკეთესო სტუდენტის ქულა", max_score)

elif page == "➕ სტუდენტის დამატება":
    st.title("➕ სტუდენტის დამატება")

    with st.form("add_student_form"):
        full_name = st.text_input("სახელი და გვარი")
        age = st.slider("ასაკი", min_value=10, max_value=100, value=18)
        city = st.selectbox(
            "ქალაქი", ["თბილისი", "ბათუმი", "ქუთაისი", "რუსთავი", "გორი", "სხვა"]
        )
        language = st.radio(
            "პროგრამირების ენა", ["Python", "C#", "Java", "JavaScript", "C++"]
        )
        score = st.slider("შეფასება (0–100)", min_value=0, max_value=100, value=50)
        comment = st.text_area("დამატებითი კომენტარი")

        submitted = st.form_submit_button("სტუდენტის დამატება")

        if submitted:
            if not full_name.strip():
                st.error("სახელი და გვარი არ უნდა იყოს ცარიელი.")
            elif not (10 <= age <= 100):
                st.error("ასაკი უნდა იყოს 10-დან 100-მდე.")
            elif not (0 <= score <= 100):
                st.error("შეფასება უნდა იყოს 0-დან 100-მდე.")
            else:
                student_data = {
                    "სახელი და გვარი": full_name.strip(),
                    "ასაკი": age,
                    "ქალაქი": city,
                    "პროგრამირების ენა": language,
                    "შეფასება": score,
                    "დამატებითი კომენტარი": comment,
                }
                st.session_state.students.append(student_data)
                st.success("სტუდენტი წარმატებით დაემატა!")

elif page == "📋 სტუდენტების სია":
    st.title("📋 სტუდენტების სია")
    students = st.session_state.students
    if not students:
        st.info("სტუდენტები ჯერ არ არიან დამატებული.")
    else:
        cities = ["ყველა"] + list(set(s["ქალაქი"] for s in students))
        selected_city = st.selectbox("გაფილტრეთ ქალაქის მიხედვით:", cities)

        if selected_city == "ყველა":
            filtered_students = students
        else:
            filtered_students = [
                s for s in students if s["ქალაქი"] == selected_city
            ]
        st.dataframe(filtered_students)
        with st.expander("სტუდენტების შეფასებების და დეტალების ნახვა"):
            for s in filtered_students:
                st.write(
                    f"**{s['სახელი და გვარი']}** — შეფასება: {s['შეფასება']} | ქალაქი: {s['ქალაქი']} | ენა: {s['პროგრამირების ენა']}"
                )
                if s["დამატებითი კომენტარი"]:
                    st.write(f"კომენტარი: {s['დამატებითი კომენტარი']}")
                st.write("---")

elif page == "📊 სტატისტიკა":
    st.title("📊 სტატისტიკა")

    students = st.session_state.students

    if not students:
        st.info("სტატისტიკის სანახავად ჯერ დაამატეთ სტუდენტები.")
    else:
        scores = [s["შეფასება"] for s in students]
        avg_score = round(sum(scores) / len(scores), 2)
        highest_score = max(scores)
        lowest_score = min(scores)
        high_achievers = len([s for s in scores if s >= 90])

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("საშუალო შეფასება", avg_score)
        with col2:
            st.metric("ყველაზე მაღალი შეფასება", highest_score)
        with col3:
            st.metric("ყველაზე დაბალი შეფასება", lowest_score)
        with col4:
            st.metric("90 ან მეტი ქულა", high_achievers)
        st.subheader("სტუდენტების შეფასებების გრაფიკი")
        st.line_chart(scores)
        st.subheader("სტუდენტების ქულების ვიზუალიზაცია")
        st.bar_chart(scores)

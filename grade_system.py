
import streamlit as st
import pandas as pd

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    /* ---------- Main App ---------- */

    .stApp {
        background: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* ---------- Sidebar ---------- */

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    /* ---------- Header ---------- */

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 0;
    }

    .main-subtitle {
        color: #64748b;
        font-size: 16px;
        margin-top: 5px;
        margin-bottom: 25px;
    }

    /* ---------- Metric Cards ---------- */

    .metric-card {
        background: white;
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(15, 23, 42, 0.05);
    }

    .metric-title {
        color: #64748b;
        font-size: 14px;
        font-weight: 600;
    }

    .metric-value {
        color: #0f172a;
        font-size: 30px;
        font-weight: 800;
        margin-top: 5px;
    }

    /* ---------- Section Cards ---------- */

    .section-card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(15, 23, 42, 0.04);
        margin-bottom: 20px;
    }

    /* ---------- Student Card ---------- */

    .student-card {
        background: white;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #e2e8f0;
        margin-bottom: 15px;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
    }

    .student-name {
        font-size: 20px;
        font-weight: 700;
        color: #0f172a;
    }

    .student-id {
        font-size: 13px;
        color: #64748b;
    }

    /* ---------- Buttons ---------- */

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        border: 1px solid #cbd5e1;
    }

    /* ---------- Dataframe ---------- */

    [data-testid="stDataFrame"] {
        border-radius: 15px;
        overflow: hidden;
    }

    /* ---------- Footer ---------- */

    .footer {
        text-align: center;
        color: #94a3b8;
        margin-top: 40px;
        font-size: 13px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "students" not in st.session_state:
    st.session_state.students = []


# ============================================================
# GRADE CALCULATION
# ============================================================

def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def calculate_result(average):
    if average >= 50:
        return "PASS"
    return "FAIL"


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <h1 style="font-size:28px;">🎓 Grade Manager</h1>
        <p style="color:#94a3b8;">
        Student performance management system
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "📊 Dashboard",
            "➕ Add Student",
            "👨‍🎓 Students",
            "🏆 Rankings"
        ]
    )

    st.divider()

    st.markdown("### 📌 Grading System")

    st.markdown("""
    **A+** → 90–100  
    **A** → 80–89  
    **B** → 70–79  
    **C** → 60–69  
    **D** → 50–59  
    **F** → Below 50
    """)

    st.divider()

    st.caption("Student Grade Manager v1.0")


# ============================================================
# DASHBOARD
# ============================================================

if page == "📊 Dashboard":

    st.markdown(
        '<div class="main-title">📊 Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Overview of student academic performance'
        '</div>',
        unsafe_allow_html=True
    )

    students = st.session_state.students

    # Metrics
    total_students = len(students)

    if total_students > 0:

        averages = [s["average"] for s in students]

        class_average = sum(averages) / total_students

        passed = sum(
            1 for s in students
            if s["result"] == "PASS"
        )

        failed = total_students - passed

        pass_rate = (passed / total_students) * 100

        top_student = max(
            students,
            key=lambda x: x["average"]
        )

    else:

        class_average = 0
        passed = 0
        failed = 0
        pass_rate = 0
        top_student = None

    # Metric cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">TOTAL STUDENTS</div>
                <div class="metric-value">👨‍🎓 {total_students}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">CLASS AVERAGE</div>
                <div class="metric-value">📊 {class_average:.1f}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">PASS RATE</div>
                <div class="metric-value">✅ {pass_rate:.1f}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:

        top_name = (
            top_student["name"]
            if top_student
            else "—"
        )

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">TOP STUDENT</div>
                <div class="metric-value">🏆 {top_name}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # Charts
    if students:

        st.markdown("### 📈 Performance Overview")

        col1, col2 = st.columns(2)

        df = pd.DataFrame(students)

        with col1:

            st.markdown("#### Grade Distribution")

            grade_counts = (
                df["grade"]
                .value_counts()
                .sort_index()
            )

            st.bar_chart(grade_counts)

        with col2:

            st.markdown("#### Student Averages")

            chart_df = df[
                ["name", "average"]
            ].set_index("name")

            st.bar_chart(chart_df)

        # Pass / Fail
        st.markdown("### ✅ Result Summary")

        result_counts = (
            df["result"]
            .value_counts()
        )

        st.bar_chart(result_counts)

    else:

        st.info(
            "No students added yet. "
            "Go to **➕ Add Student** to create your first student."
        )


# ============================================================
# ADD STUDENT
# ============================================================

elif page == "➕ Add Student":

    st.markdown(
        '<div class="main-title">➕ Add Student</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Enter student details and subject marks'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-card">',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

    with col2:

        student_id = st.text_input(
            "Student ID",
            placeholder="Example: STU001"
        )

    st.markdown("### 📚 Subject Marks")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        math = st.number_input(
            "Mathematics",
            min_value=0,
            max_value=100,
            value=0
        )

    with col2:
        science = st.number_input(
            "Science",
            min_value=0,
            max_value=100,
            value=0
        )

    with col3:
        english = st.number_input(
            "English",
            min_value=0,
            max_value=100,
            value=0
        )

    with col4:
        computer = st.number_input(
            "Computer",
            min_value=0,
            max_value=100,
            value=0
        )

    with col5:
        social = st.number_input(
            "Social Studies",
            min_value=0,
            max_value=100,
            value=0
        )

    st.write("")

    if st.button(
        "➕ Add Student",
        type="primary",
        use_container_width=True
    ):

        if not name.strip():

            st.error("Please enter the student name.")

        elif not student_id.strip():

            st.error("Please enter the student ID.")

        elif any(
            s["student_id"] == student_id
            for s in st.session_state.students
        ):

            st.error("Student ID already exists.")

        else:

            marks = {
                "Mathematics": math,
                "Science": science,
                "English": english,
                "Computer": computer,
                "Social Studies": social
            }

            total = sum(marks.values())

            average = total / len(marks)

            grade = calculate_grade(average)

            result = calculate_result(average)

            student = {
                "student_id": student_id.upper(),
                "name": name.strip(),
                "Mathematics": math,
                "Science": science,
                "English": english,
                "Computer": computer,
                "Social Studies": social,
                "total": total,
                "average": average,
                "grade": grade,
                "result": result
            }

            st.session_state.students.append(student)

            st.success(
                f"🎉 {name} added successfully!"
            )

            st.balloons()

    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# STUDENTS
# ============================================================

elif page == "👨‍🎓 Students":

    st.markdown(
        '<div class="main-title">👨‍🎓 Students</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Search, view and manage student records'
        '</div>',
        unsafe_allow_html=True
    )

    students = st.session_state.students

    if not students:

        st.info("No students available.")

    else:

        search = st.text_input(
            "🔎 Search Student",
            placeholder="Search by name or student ID..."
        )

        filtered_students = [
            s for s in students
            if search.lower() in s["name"].lower()
            or search.lower() in s["student_id"].lower()
        ]

        st.write(
            f"Showing **{len(filtered_students)}** student(s)"
        )

        for index, student in enumerate(filtered_students):

            st.markdown(
                f"""
                <div class="student-card">

                    <div class="student-name">
                        🎓 {student["name"]}
                    </div>

                    <div class="student-id">
                        ID: {student["student_id"]}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "Average",
                    f'{student["average"]:.1f}%'
                )

            with col2:
                st.metric(
                    "Total",
                    f'{student["total"]}/500'
                )

            with col3:
                st.metric(
                    "Grade",
                    student["grade"]
                )

            with col4:
                st.metric(
                    "Result",
                    student["result"]
                )

            with st.expander("📖 View Subject Marks"):

                marks_df = pd.DataFrame({
                    "Subject": [
                        "Mathematics",
                        "Science",
                        "English",
                        "Computer",
                        "Social Studies"
                    ],
                    "Marks": [
                        student["Mathematics"],
                        student["Science"],
                        student["English"],
                        student["Computer"],
                        student["Social Studies"]
                    ]
                })

                st.dataframe(
                    marks_df,
                    hide_index=True,
                    use_container_width=True
                )

            if st.button(
                "🗑️ Delete Student",
                key=f"delete_{student['student_id']}"
            ):

                st.session_state.students = [
                    s for s in st.session_state.students
                    if s["student_id"]
                    != student["student_id"]
                ]

                st.success(
                    f'{student["name"]} deleted.'
                )

                st.rerun()

            st.divider()


# ============================================================
# RANKINGS
# ============================================================

elif page == "🏆 Rankings":

    st.markdown(
        '<div class="main-title">🏆 Student Rankings</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-subtitle">'
        'Top-performing students'
        '</div>',
        unsafe_allow_html=True
    )

    students = st.session_state.students

    if not students:

        st.info("No student data available.")

    else:

        ranking = sorted(
            students,
            key=lambda x: x["average"],
            reverse=True
        )

        ranking_data = []

        for position, student in enumerate(
            ranking,
            start=1
        ):

            if position == 1:
                medal = "🥇"
            elif position == 2:
                medal = "🥈"
            elif position == 3:
                medal = "🥉"
            else:
                medal = f"#{position}"

            ranking_data.append({
                "Rank": medal,
                "Student ID": student["student_id"],
                "Student": student["name"],
                "Average": f'{student["average"]:.1f}%',
                "Grade": student["grade"],
                "Result": student["result"]
            })

        ranking_df = pd.DataFrame(ranking_data)

        st.dataframe(
            ranking_df,
            hide_index=True,
            use_container_width=True
        )

        st.markdown("### 🌟 Top Performers")

        top_three = ranking[:3]

        cols = st.columns(len(top_three))

        for col, student in zip(
            cols,
            top_three
        ):

            with col:

                st.markdown(
                    f"""
                    <div class="metric-card"
                         style="text-align:center;">

                        <div style="font-size:45px;">
                            🏆
                        </div>

                        <div style="
                            font-size:20px;
                            font-weight:700;
                            color:#0f172a;
                        ">
                            {student["name"]}
                        </div>

                        <div style="
                            color:#64748b;
                            margin-top:5px;
                        ">
                            {student["student_id"]}
                        </div>

                        <div style="
                            font-size:30px;
                            font-weight:800;
                            margin-top:15px;
                        ">
                            {student["average"]:.1f}%
                        </div>

                        <div style="
                            color:#64748b;
                        ">
                            Grade {student["grade"]}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True
                )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        🎓 Student Grade Manager &nbsp; • &nbsp;
        Built with Python + Streamlit
    </div>
    """,
    unsafe_allow_html=True
)


import streamlit as st
import mysql.connector

# 1. Connect Python to MySQL
db = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "easypermit_db"
}

def connect():
    return mysql.connector.connect(**db)

st.set_page_config(page_title="EasyPermit", page_icon="🏭")
st.title("EasyPermit")
st.write("Smart Industrial Approval & Compliance Platform")

# 2. Login / Registration
if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    choice = st.sidebar.radio("Choose", ["Login", "Register", "Track Application"])

    if choice == "Register":
        st.header("Business User Registration")
        name = st.text_input("Your Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            if name and email and password:
                con = connect()
                cur = con.cursor()
                try:
                    cur.execute(
                        "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, 'applicant')",
                        (name, email, password)
                    )
                    con.commit()
                    st.success("Registration successful. Please login.")
                except mysql.connector.Error:
                    st.error("This email may already be registered.")
                cur.close()
                con.close()
            else:
                st.warning("Please fill all the fields.")

    elif choice == "Login":
        st.header("Login")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            con = connect()
            cur = con.cursor()
            cur.execute(
                "SELECT id, name, role FROM users WHERE email=%s AND password=%s",
                (email, password)
            )
            user = cur.fetchone()
            cur.close()
            con.close()

            if user:
                st.session_state.user = {
                    "id": user[0],
                    "name": user[1],
                    "role": user[2]
                }
                st.rerun()
            else:
                st.error("Invalid email or password.")

        st.info("Demo officer: officer@easypermit.demo | Password: Officer@123")

    else:
        st.header("Track Application")
        app_code = st.text_input("Enter Application ID")

        if st.button("Track"):
            con = connect()
            cur = con.cursor()
            cur.execute(
                "SELECT business_name, district, status FROM applications WHERE application_code=%s",
                (app_code,)
            )
            result = cur.fetchone()
            if result:
                st.success("Application found")
                st.write("Business:", result[0])
                st.write("District:", result[1])
                st.write("Status:", result[2])

                cur.execute(
                    "SELECT department_name, status FROM approvals WHERE application_code=%s",
                    (app_code,)
                )
                for row in cur.fetchall():
                    st.write(row[0] + ":", row[1])
            else:
                st.error("Application ID not found.")
            cur.close()
            con.close()

# 3. Applicant page
else:
    user = st.session_state.user
    st.sidebar.write("Logged in as:", user["name"])

    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.rerun()

    if user["role"] == "applicant":
        st.header("Applicant Dashboard")
        page = st.sidebar.radio("Menu", ["Submit Application", "My Applications"])

        if page == "Submit Application":
            st.subheader("New Industrial Application")
            business = st.text_input("Business / Industry Name")
            industry = st.selectbox(
                "Industry Type",
                ["Textile Manufacturing", "Food Processing", "Engineering / Manufacturing", "Other"]
            )
            district = st.selectbox(
                "District",
                ["Coimbatore", "Chennai", "Madurai", "Salem", "Erode", "Tiruppur",
                 "Trichy", "Thanjavur", "Vellore", "Other"]
            )
            project_size = st.selectbox("Project Size", ["Small", "Medium", "Large"])

            if st.button("Submit Application"):
                if business:
                    con = connect()
                    cur = con.cursor()
                    cur.execute(
                        """INSERT INTO applications
                        (user_id, business_name, industry_type, district, project_size)
                        VALUES (%s, %s, %s, %s, %s)""",
                        (user["id"], business, industry, district, project_size)
                    )
                    new_id = cur.lastrowid
                    app_code = "EP" + str(new_id).zfill(5)
                    cur.execute(
                        "UPDATE applications SET application_code=%s WHERE id=%s",
                        (app_code, new_id)
                    )

                    # Create three department review entries
                    departments = [
                        "Fire Safety Department",
                        "Pollution Control Department",
                        "Electricity Department"
                    ]
                    for department in departments:
                        cur.execute(
                            "INSERT INTO approvals (application_code, department_name) VALUES (%s, %s)",
                            (app_code, department)
                        )

                    con.commit()
                    cur.close()
                    con.close()
                    st.success("Application submitted successfully!")
                    st.write("Your Application ID:", app_code)
                else:
                    st.warning("Please enter your business name.")

        else:
            st.subheader("My Applications")
            con = connect()
            cur = con.cursor()
            cur.execute(
                "SELECT application_code, business_name, district, status FROM applications WHERE user_id=%s",
                (user["id"],)
            )
            rows = cur.fetchall()
            if rows:
                for row in rows:
                    st.write("Application ID:", row[0])
                    st.write("Business:", row[1])
                    st.write("District:", row[2])
                    st.write("Status:", row[3])
                    st.divider()
            else:
                st.info("You have not submitted any applications.")
            cur.close()
            con.close()

    # 4. Officer page
    else:
        st.header("Officer Dashboard")
        con = connect()
        cur = con.cursor()
        cur.execute(
            "SELECT application_code, business_name, district, status FROM applications ORDER BY id DESC"
        )
        applications = cur.fetchall()

        if not applications:
            st.info("No applications submitted yet.")

        for app in applications:
            st.subheader(app[0] + " - " + app[1])
            st.write("District:", app[2])
            st.write("Overall Status:", app[3])

            cur.execute(
                "SELECT id, department_name, status FROM approvals WHERE application_code=%s",
                (app[0],)
            )
            approvals = cur.fetchall()

            for approval in approvals:
                st.write(approval[1])
                new_status = st.selectbox(
                    "Approval Status",
                    ["Pending", "Under Review", "Approved", "Rejected", "More Information Required"],
                    key="status_" + str(approval[0])
                )
                if st.button("Update " + approval[1], key="update_" + str(approval[0])):
                    cur.execute(
                        "UPDATE approvals SET status=%s WHERE id=%s",
                        (new_status, approval[0])
                    )

                    # Update the overall application status
                    cur.execute(
                        """SELECT COUNT(*), SUM(status='Approved'), SUM(status='Rejected')
                        FROM approvals WHERE application_code=%s""",
                        (app[0],)
                    )
                    total, approved, rejected = cur.fetchone()

                    if rejected:
                        overall_status = "Action Required"
                    elif total == approved:
                        overall_status = "Approved"
                    else:
                        overall_status = "Under Review"

                    cur.execute(
                        "UPDATE applications SET status=%s WHERE application_code=%s",
                        (overall_status, app[0])
                    )

                    con.commit()
                    st.success("Department status updated.")
                    st.rerun()

            st.divider()

        cur.close()
        con.close()

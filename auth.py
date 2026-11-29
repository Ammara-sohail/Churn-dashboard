import sqlite3
import hashlib
import secrets
import hmac

# Database connection

def connect_db():
    conn = sqlite3.connect("users.db")
    return conn


# Create user table

def create_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Password hashing

def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    )

    return hashed.hex(), salt


# User Signup

def signup(username, email, password):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        password_hash, salt = hash_password(password)

        cursor.execute("""
            INSERT INTO users
            (username, email, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (username, email, password_hash, salt))

        conn.commit()
        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "Username or email already exists."

    finally:
        conn.close()


# User Login

def login(username, password):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT password_hash, salt
        FROM users
        WHERE username = ?
    """, (username,))

    user = cursor.fetchone()
    conn.close()

    if user is None:
        return False

    stored_hash, salt = user

    entered_hash, _ = hash_password(password, salt)

    return hmac.compare_digest(stored_hash, entered_hash)


# Initialize database

create_table()
# STREAMLIT AUTHENTICATION UI


def show_auth_page():

    import streamlit as st

    st.title("Customer Churn Prediction")
    st.subheader("Welcome! Please Login or Signup")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    # LOGIN SECTION
    with tab1:
        with st.form("login_form"):

            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            login_button = st.form_submit_button("Login")

            if login_button:

                if login(username, password):
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = username
                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error("Invalid username or password.")

    # SIGNUP SECTION
    with tab2:
        with st.form("signup_form"):

            new_username = st.text_input("Create Username")
            new_email = st.text_input("Email")
            new_password = st.text_input(
                "Create Password", type="password"
            )
            confirm_password = st.text_input(
                "Confirm Password", type="password"
            )

            signup_button = st.form_submit_button("Create Account")

            if signup_button:

                if not new_username or not new_email or not new_password:
                    st.warning("Please fill all fields.")

                elif new_password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success, message = signup(
                        new_username.strip(),
                        new_email.strip().lower(),
                        new_password
                    )

                    if success:
                        st.success(message)
                        st.info("Now go to Login tab.")
                    else:
                        st.error(message)

    return st.session_state.get("logged_in", False)
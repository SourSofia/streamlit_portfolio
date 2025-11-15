import streamlit as st

# Page config
st.set_page_config(
    page_title="Sofia Bianca | Portfolio",
    page_icon="💫",
    layout="wide",
)

# Header
st.title("💫 My Autobiography & Portfolio")
st.caption("Made with Streamlit<3")

# Sidebar Navigation
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to:", ["Autobiography", "Portfolio"])

st.sidebar.markdown("### 📞 Contact")
st.sidebar.write("Email: **sofiabianca.sarno@gmail.com**")
st.sidebar.write("GitHub: **github.com/SourNo**")

st.sidebar.divider()
st.sidebar.write("✨ Thank you for visiting my site!")


# ---------------- AUTOBIOGRAPHY PAGE ----------------
if page == "Autobiography":

    st.header("🌸 Autobiography")
    st.write("Here’s a little glimpse into who I am:")

    # Two-column layout
    col1, col2 = st.columns([1, 2])

    # Photo
    with col1:
        st.image("ems.jpg", width=260)
        st.markdown("### ⭐ Quick Facts")
        st.success("📍 Lives in the Philippines")
        st.info("🎓 BS Computer Science Student")
        st.warning("🎮 Gamer • 🎨 Artist")
        st.error("💖 Loves anime, games, and creating things!")

    # Description
    with col2:
        st.markdown("""
        ### ✨ Hello! I'm **Sofia Bianca B. Sarno**
        I'm a Computer Science student who enjoys designing, coding, playing games,  
        and learning new things every day. I love creating beautiful and functional  
        digital experiences, and I’m always excited to grow and challenge myself.
        """)

        st.markdown("### 💡 My Interests")
        st.markdown("""
        - ✨ Web & App Development  
        - 🎮 Game Development  
        - 🎨 UI/UX Design  
        - 🤖 AI & Machine Learning  
        - 🖼️ Digital Art  
        """)

        # Progress bars for fun
        st.markdown("### 📊 My Skill Confidence Levels")
        st.progress(60)
        st.caption("Programming")

        st.progress(80)
        st.caption("UI/UX Design")

        st.progress(70)
        st.caption("Game Development")

    st.divider()

    # Tabs for personal info
    about, hobbies, goals = st.tabs(["👤 Personal Info", "🎀 Hobbies", "🌟 Life Goals"])

    with about:
        st.subheader("👤 Personal Information")
        st.write("""
        - **Age:** 21 years old  
        - **Course:** Computer Science  
        - **Strengths:** Secret  
        - **Personality:** Ambitious, creative, and analytical
        """)

    with hobbies:
        st.subheader("🎀 My Current Hobbies")
        st.write("""
        - Watching anime  
        - Playing video games  
        - Painting  
        - Designing UI  
        - Coding small projects  
        """)

    with goals:
        st.subheader("🌟 My Goals")
        st.write("""
        - Become a skilled software developer  
        - Build my own game  
        - Launch a personal brand  
        - Master advanced programming concepts  
        """)


# ---------------- PORTFOLIO PAGE ----------------
elif page == "Portfolio":

    st.header("💼 Portfolio")
    st.write("These are some of the projects I've worked on:")

    # Portfolio Cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🎮 Java Swing Game")
        st.image("pandora.jpg", width=260, caption="Pandora's box")
        with st.expander("View Details"):
            st.write("A fun 2 player game created using Java Swing.")


    with col2:
        st.subheader("📱 Kotlin Launchpad App")
        st.image("launchpad.jpg", width=260, caption="Mix & Match")
        with st.expander("View Details"):
            st.write("A mobile app that plays beats and sound effects.")


    with col3:
        st.subheader("🧮 C++ DSA Activities")
        with st.expander("View Details"):
            st.write("Projects using arrays, structs, dynamic memory, and OOP.")


    st.divider()


    st.write("Thank you for exploring my portfolio! 💖")


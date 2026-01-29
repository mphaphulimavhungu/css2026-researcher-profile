import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Researcher Profile | Mphaphuli Mavhungu",
    page_icon="🎓",
    layout="wide"
)

# Sidebar
st.sidebar.title("Navigation")
section = st.sidebar.radio(
    "Go to",
    ["Profile", "Research Interests", "Projects", "Publications", "Contact"]
)

# Header
st.title("🎓 Researcher Profile")
st.subheader("Mphaphuli Mavhungu")
st.caption("Geology | Rock Engineering | Data Analysis")

st.markdown("---")

# Profile Section
if section == "Profile":
    st.header("👤 Profile")

    st.write(
        """
        I am a geology and rock engineering researcher with a strong interest in
        applied data analysis, machine learning, and geotechnical investigations.
        My work focuses on integrating traditional geological methods with modern
        computational tools such as Python, R, Artificial Neural Networks (ANN),
        and optimization techniques.

        I have hands-on experience in laboratory testing, rock mass characterization,
        and research-driven problem solving within the mining and geoscience sector.
        """
    )

# Research Interests
elif section == "Research Interests":
    st.header("🔬 Research Interests")

    st.markdown(
        """
        - Rock mechanics and rock mass characterization  
        - Drillability and blasting efficiency  
        - Artificial Neural Networks (ANN) in geosciences  
        - Genetic Algorithms and hybrid models  
        - Data-driven decision making in mining  
        - Geotechnical risk assessment  
        """
    )

# Projects
elif section == "Projects":
    st.header("📂 Research & Academic Projects")

    st.write("### Master's Research")
    st.write(
        """
        **Title:** Application of Machine Learning Techniques in Rock Drillability Prediction  
        
        - Developed predictive models using ANN and hybrid GA–ANN approaches  
        - Performed laboratory and field data analysis  
        - Used Python and R for data preprocessing, modeling, and visualization  
        """
    )

    st.write("### Additional Work")
    st.write(
        """
        - Geotechnical data analysis for mining applications  
        - Market and feasibility research studies  
        - Technical report writing and academic documentation  
        """
    )

# Publications
elif section == "Publications":
    st.header("📄 Publications")

    st.info("No published journal papers yet.")

    st.write(
        """
        - Ongoing master's thesis work intended for journal submission  
        - Conference-ready research material under development  
        """
    )

# Contact
elif section == "Contact":
    st.header("📫 Contact Information")

    st.markdown(
        """
        **Email:** mphaphulimavhungu@gmail.com  
        **Location:** Limpopo, South Africa  
        **Fields:** Geology | Rock Engineering | Data Science  
        """
    )

    st.success("Thank you for visiting my researcher profile!")

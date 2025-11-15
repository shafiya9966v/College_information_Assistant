import streamlit as st
import pandas as pd
from langchain_community.llms import Ollama
import os

# Page configuration
st.set_page_config(
    page_title="College Info Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern CSS with lighter sidebar, bigger heading, colorful input border
# Modern CSS with LARGER heading and MORE VISIBLE input border
st.markdown("""
<style>
    /* Clean white background */
    .stApp {
        background-color: #f8f9fa;
    }
    
    /* Main content area */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background-color: #ffffff;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
        /* MAXIMUM SIZE Headers */
    .main-header {
        font-size: 6rem;
        color: #2c5f2d;
        text-align: center;
        margin-bottom: 0.8rem;
        font-weight: 900;
        letter-spacing: -2px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }

    .sub-header {
        text-align: center;
        color: #6c757d;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-weight: 500;
    }
    
    /* Chat messages */
    .stChatMessage {
        background-color: #f8f9fa !important;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        font-size: 0.85rem;
        border: 1px solid #e9ecef;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        border-radius: 6px;
        height: 2.5em;
        background-color: #28a745;
        color: white;
        font-weight: 600;
        font-size: 0.85rem;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #218838;
        box-shadow: 0 4px 12px rgba(40, 167, 69, 0.3);
    }
    
    /* LIGHTER Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #e8eaf6 0%, #c5cae9 100%);
        color: #37474f;
    }
    section[data-testid="stSidebar"] .stMarkdown {
        color: #37474f;
    }
    section[data-testid="stSidebar"] h2 {
        color: #1a237e;
        font-size: 1.2rem;
        font-weight: 700;
    }
    section[data-testid="stSidebar"] .stSelectbox label {
        color: #37474f !important;
        font-weight: 600;
    }
    
    /* Metrics */
    [data-testid="stMetric"] {
        background-color: #ffffff;
        padding: 12px;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    [data-testid="stMetricValue"] {
        font-size: 1.5rem;
        color: #28a745;
        font-weight: 700;
    }
    
    /* Info cards */
    .info-card {
        background-color: #ffffff;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
        border-left: 3px solid #5c6bc0;
        font-size: 0.8rem;
        line-height: 1.6;
        color: #37474f;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    
    /* Text sizing */
    p, li, span {
        font-size: 0.85rem;
        color: #495057;
    }
    
    h3 {
        font-size: 1rem;
        color: #2c5f2d;
        font-weight: 600;
    }
    
    h4 {
        font-size: 0.9rem;
        color: #28a745;
        font-weight: 600;
    }
    
    /* MUCH MORE VISIBLE Colorful Input Border */
    .stChatInputContainer {
        background-color: white;
        border-radius: 12px;
        padding: 4px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 75%, #00f2fe 100%);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }
    
    .stChatInputContainer > div {
        background-color: white;
        border-radius: 8px;
    }
    
    /* Input field with thick colorful border */
    [data-testid="stChatInput"] {
        border: 4px solid transparent !important;
        background: linear-gradient(white, white) padding-box,
                    linear-gradient(90deg, #667eea, #764ba2, #f093fb, #4facfe, #00f2fe) border-box !important;
        border-radius: 10px !important;
        box-shadow: 0 0 20px rgba(102, 126, 234, 0.3) !important;
    }
    
    [data-testid="stChatInput"]:focus-within {
        box-shadow: 0 0 30px rgba(102, 126, 234, 0.5) !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border-radius: 6px;
        font-size: 0.85rem;
    }
    
    /* Divider */
    hr {
        border-color: #e9ecef;
    }
</style>
""", unsafe_allow_html=True)


# Header
st.markdown('<p style="font-size: 4rem; color: #2c5f2d; text-align: center; font-weight: 900; margin-bottom: 0.5rem; letter-spacing: -2px;">🎓 College Information Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered • Instant Search • 100% Free</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    model_name = st.selectbox(
        "AI Model",
        ["gemma2:2b", "llama3.2", "mistral"],
        index=0
    )
    
    st.markdown("---")
    
    # Database stats
    if os.path.exists(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\teachers.csv'):
        teachers = pd.read_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\teachers.csv')
        students = pd.read_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\students.csv')
        
        st.markdown("## 📊 Database")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Teachers", len(teachers))
        with col2:
            st.metric("Students", len(students))
        
        st.metric("Departments", teachers['department'].nunique())
    
    st.markdown("---")
    
    # Instructions
    st.markdown("## 📖 Guide")
    
    st.markdown("""
    <div class="info-card">
    <b>🔍 Search People</b><br>
    • Full name: "Anvi Sinha"<br>
    • By department<br>
    • Teacher or student
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-card">
    <b>📊 Statistics</b><br>
    • "How many in CSE?"<br>
    • "Count section A"<br>
    • Department totals
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-card">
    <b>📧 Contact</b><br>
    • Email addresses<br>
    • Phone numbers<br>
    • Office hours
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Controls
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Load data
@st.cache_data
def load_data():
    teachers = pd.read_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\teachers.csv')
    students = pd.read_csv(r'C:\Users\shafiiya shaik\Desktop\CLG_AI_bot\students.csv')
    return teachers, students

teachers_df, students_df = load_data()

def enhanced_search(query, teachers_df, students_df):
    """Improved search with EXACT name matching priority"""
    query_lower = query.lower()
    
    results = {
        'teachers': [],
        'students': [],
        'counts': {},
        'type': 'search'
    }
    
    # Detect counting queries
    is_counting = any(word in query_lower for word in ['how many', 'count', 'number', 'total'])
    is_teacher_query = any(word in query_lower for word in ['teacher', 'professor', 'faculty'])
    is_student_query = any(word in query_lower for word in ['student', 'students'])
    
    if is_counting:
        results['type'] = 'count'
        
        for dept in students_df['department'].unique():
            if dept.lower() in query_lower:
                count = len(students_df[students_df['department'] == dept])
                results['counts'][f"Students in {dept}"] = count
        
        for year in students_df['year'].unique():
            if str(year).lower() in query_lower:
                count = len(students_df[students_df['year'] == year])
                results['counts'][f"{year}"] = count
        
        if 'section' in students_df.columns:
            for section in students_df['section'].unique():
                if f"section {section}".lower() in query_lower:
                    count = len(students_df[students_df['section'] == section])
                    results['counts'][f"Section {section}"] = count
        
        if is_teacher_query:
            for dept in teachers_df['department'].unique():
                if dept.lower() in query_lower:
                    count = len(teachers_df[teachers_df['department'] == dept])
                    results['counts'][f"Teachers in {dept}"] = count
        
        if not results['counts']:
            results['counts']['Total Students'] = len(students_df)
            results['counts']['Total Teachers'] = len(teachers_df)
    
    # Extract name
    stopwords = ['teacher', 'professor', 'student', 'details', 'info', 'which', 
                 'department', 'belongs', 'to', 'is', 'the', 'what', 'who', 'of']
    query_words = [w for w in query_lower.split() if w not in stopwords and len(w) > 1]
    potential_name = ' '.join(query_words)
    
    # Search teachers
    if is_teacher_query or (not is_student_query and not is_counting):
        exact_matches = []
        partial_matches = []
        
        for _, row in teachers_df.iterrows():
            if 'name' in teachers_df.columns:
                name = str(row['name']).lower()
                if potential_name in name or name in potential_name:
                    exact_matches.append(row.to_dict())
                elif any(qw in name for qw in query_words if len(qw) > 2):
                    partial_matches.append(row.to_dict())
        
        results['teachers'] = exact_matches + partial_matches[:3]
    
    # Search students
    if is_student_query or (not is_teacher_query and not is_counting):
        exact_matches = []
        partial_matches = []
        
        for _, row in students_df.iterrows():
            if 'name' in students_df.columns:
                name = str(row['name']).lower()
                if potential_name in name or name in potential_name:
                    exact_matches.append(row.to_dict())
                elif any(qw in name for qw in query_words if len(qw) > 2):
                    partial_matches.append(row.to_dict())
        
        results['students'] = exact_matches + partial_matches[:3]
    
    return results

# Initialize messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🤖"):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("💬 Ask about students or teachers..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)
    
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("🔍 Searching..."):
            results = enhanced_search(prompt, teachers_df, students_df)
            
            response_parts = []
            
            # Counts
            if results['counts']:
                response_parts.append("### 📊 Count Results\n\n")
                for label, count in results['counts'].items():
                    response_parts.append(f"**{label}:** {count}\n\n")
                response_parts.append("\n")
            
            # Teachers
            if results['teachers']:
                response_parts.append(f"### 👨‍🏫 Found {len(results['teachers'])} Teacher(s)\n\n")
                for i, t in enumerate(results['teachers'][:3], 1):
                    response_parts.append(f"#### 🎓 Teacher {i}\n\n")
                    response_parts.append(f"**Name:** {t.get('name', 'N/A')}\n\n")
                    response_parts.append(f"**Department:** {t.get('department', 'N/A')}\n\n")
                    response_parts.append(f"**Designation:** {t.get('designation', 'N/A')}\n\n")
                    if 'specialization' in t:
                        response_parts.append(f"**Specialization:** {t['specialization']}\n\n")
                    if 'email' in t:
                        response_parts.append(f"📧 **Email:** {t['email']}\n\n")
                    if 'phone' in t:
                        response_parts.append(f"📱 **Phone:** {t['phone']}\n\n")
                    if 'office_hours' in t:
                        response_parts.append(f"🕐 **Office Hours:** {t['office_hours']}\n\n")
                    response_parts.append("---\n\n")
            
            # Students
            if results['students']:
                response_parts.append(f"### 👨‍🎓 Found {len(results['students'])} Student(s)\n\n")
                for i, s in enumerate(results['students'][:3], 1):
                    response_parts.append(f"#### 📚 Student {i}\n\n")
                    response_parts.append(f"**Name:** {s.get('name', 'N/A')}\n\n")
                    response_parts.append(f"**Roll Number:** {s.get('roll_number', 'N/A')}\n\n")
                    response_parts.append(f"**Department:** {s.get('department', 'N/A')}\n\n")
                    response_parts.append(f"**Year:** {s.get('year', 'N/A')}\n\n")
                    if 'section' in s:
                        response_parts.append(f"**Section:** {s['section']}\n\n")
                    if 'email' in s:
                        response_parts.append(f"📧 **Email:** {s['email']}\n\n")
                    if 'phone' in s:
                        response_parts.append(f"📱 **Phone:** {s['phone']}\n\n")
                    response_parts.append("---\n\n")
            
            if response_parts:
                formatted_response = ''.join(response_parts)
                st.markdown(formatted_response)
                st.session_state.messages.append({"role": "assistant", "content": formatted_response})
            else:
                msg = "### ❌ No Results\n\nTry different keywords or check spelling."
                st.markdown(msg)
                st.session_state.messages.append({"role": "assistant", "content": msg})

# Example queries
if len(st.session_state.messages) == 0:
    st.markdown("### 💡 Quick Start Examples")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**🔍 Find People**")
        st.caption("• Anvi Sinha department")
        st.caption("• Teacher Girish")
        st.caption("• CSE students")
    
    with col2:
        st.markdown("**📊 Count**")
        st.caption("• How many in CSE?")
        st.caption("• Count section A")
        st.caption("• Electronics teachers")
    
    with col3:
        st.markdown("**📧 Contact**")
        st.caption("• Email of [name]")
        st.caption("• Phone of [name]")
        st.caption("• Office hours")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #6c757d; font-size: 0.75rem;'>🎓 College Info Assistant • AI-Powered Search</p>", unsafe_allow_html=True)

"""
Company Research Assistant - Simple Implementation
Streamlit UI for generating company account plans
"""
import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
from research_utils import run_research, format_raw_data
from prompts import (
    get_full_plan_prompt,
    get_section_edit_prompt,
    get_conflict_detection_prompt
)

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Page configuration
st.set_page_config(
    page_title="Company Research Assistant",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        color: #262730;
        font-weight: 500;
    }
    .user-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        background-color: #e3f2fd;
        color: #0d47a1;
        font-weight: 500;
        border-left: 4px solid #1976d2;
    }
    .ai-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        background-color: #f5f5f5;
        color: #212121;
        border-left: 4px solid #4caf50;
    }
    .research-update {
        padding: 0.8rem;
        margin: 0.3rem 0;
        border-radius: 0.5rem;
        background-color: #fff3e0;
        color: #e65100;
        font-weight: 500;
        border-left: 3px solid #ff9800;
        font-size: 0.95rem;
    }
    .section-container {
        border: 1px solid #e0e0e0;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .stButton>button {
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'research_data' not in st.session_state:
    st.session_state.research_data = None
if 'account_plan' not in st.session_state:
    st.session_state.account_plan = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'editing_section' not in st.session_state:
    st.session_state.editing_section = None
if 'user_persona' not in st.session_state:
    st.session_state.user_persona = "Efficient user"
if 'research_updates' not in st.session_state:
    st.session_state.research_updates = []
if 'show_chat' not in st.session_state:
    st.session_state.show_chat = False


def add_chat_message(message, sender="system"):
    """Add message to chat history"""
    st.session_state.chat_history.append({
        'sender': sender,
        'message': message
    })


def add_research_update(message):
    """Add live research update"""
    st.session_state.research_updates.append(message)


def chat_with_assistant(question, company_name, research_data, user_persona):
    """Generate AI response to user questions using LLM"""
    
    # Format research data
    raw_data = format_raw_data(research_data)
    
    # Adjust response style based on persona
    persona_instructions = {
        "Efficient user": "Keep your response concise and to the point (2-3 sentences).",
        "Confused user": "Be very clear and ask clarifying questions if the question is ambiguous.",
        "Chatty user": "Provide a detailed, conversational response with examples and context.",
        "Deep-dive user": "Provide an in-depth, comprehensive analysis with all available details."
    }
    
    instruction = persona_instructions.get(user_persona, "Provide a clear and helpful response.")
    
    # Create prompt
    prompt = f"""You are a helpful research assistant analyzing {company_name}.

User Question: {question}

Available Research Data:
{raw_data[:3000]}  # Limit to avoid token overflow

User Persona: {user_persona}
Instruction: {instruction}

Provide a helpful answer based on the research data. If the data doesn't contain the answer, say so politely.
"""
    
    # Call LLM
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)
    
    return response.text


def generate_account_plan(company_name, research_data, focus_areas=""):
    """Generate complete account plan using LLM"""

    # Format research data
    raw_data = format_raw_data(research_data)

    # Create prompt
    prompt = get_full_plan_prompt(company_name, raw_data, focus_areas)

    # Call LLM (using gemini-2.5-flash which is always available)
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)

    return response.text


def edit_section(company_name, section_name, current_content, edit_instructions, research_data):
    """Edit a specific section of the account plan"""

    raw_data = format_raw_data(research_data)

    prompt = get_section_edit_prompt(
        company_name,
        section_name,
        current_content,
        edit_instructions,
        raw_data
    )

    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)

    return response.text


def parse_account_plan(plan_text):
    """Parse account plan into sections"""
    sections = {}
    current_section = None
    current_content = []

    lines = plan_text.split('\n')

    section_markers = [
        'EXECUTIVE SUMMARY',
        'COMPANY OVERVIEW',
        'FINANCIAL SNAPSHOT',
        'LEADERSHIP',
        'PRODUCTS & SERVICES',
        'RECENT NEWS',
        'SWOT ANALYSIS',
        'OPPORTUNITIES FOR ENGAGEMENT',
        'RISKS / OBJECTIONS',
        'NEXT STEPS',
        'SOURCES & EVIDENCE'
    ]

    for line in lines:
        # Check if line is a section header
        is_section = False
        for marker in section_markers:
            if marker in line.upper() and line.startswith('#'):
                is_section = True
                # Save previous section
                if current_section:
                    sections[current_section] = '\n'.join(current_content).strip()
                # Start new section
                current_section = marker
                current_content = [line]
                break

        if not is_section and current_section:
            current_content.append(line)

    # Save last section
    if current_section:
        sections[current_section] = '\n'.join(current_content).strip()

    return sections


# ============================================================
# MAIN APP
# ============================================================

# ============================================================
# SECTION 1: HEADER
# ============================================================
st.markdown('<div class="main-header">🔍 Company Research Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-powered assistant to research companies and generate account plans</div>', unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# SECTION 2: USER INPUTS
# ============================================================

st.subheader("📝 Research Configuration")

col1, col2 = st.columns([2, 1])

with col1:
    company_name = st.text_input(
        "🏢 Enter Company Name (Required)*",
        placeholder="e.g., Microsoft, Tesla, Amazon, Zomato, Infosys",
        help="Enter the name of the company you want to research"
    )

with col2:
    # User Persona Selection
    user_persona = st.selectbox(
        "👤 Select Your Style",
        ["Efficient user", "Confused user", "Chatty user", "Deep-dive user"],
        help="Choose how detailed you want the responses to be"
    )
    st.session_state.user_persona = user_persona

focus_areas = st.text_area(
    "🎯 What do you want me to focus on? (Optional)",
    placeholder="e.g., Financials, SWOT, leadership, tech stack, cloud services, AI products",
    height=100,
    help="Optional: Specify particular areas to focus on for deeper personalization"
)

start_button = st.button("🚀 Start Research", type="primary", use_container_width=True)

st.markdown("---")

# ============================================================
# SECTION 3: LIVE RESEARCH UPDATES (AGENTIC BEHAVIOR)
# ============================================================

if start_button and company_name:
    st.session_state.chat_history = []  # Reset chat
    st.session_state.research_updates = []  # Reset research updates
    st.session_state.show_chat = True
    
    # Add initial message
    add_research_update(f"🚀 Starting research for **{company_name}**...")
    add_research_update(f"👤 Using **{st.session_state.user_persona}** mode")
    
    # Display live updates section
    st.subheader("🔄 Live Research Updates")
    update_container = st.container()
    
    with update_container:
        for update in st.session_state.research_updates:
            st.markdown(f'<div class="research-update">{update}</div>', unsafe_allow_html=True)
    
    # Simulate research steps with live updates
    add_research_update("🌐 Fetching company website info...")
    st.markdown(f'<div class="research-update">🌐 Fetching company website info...</div>', unsafe_allow_html=True)
    
    add_research_update("📊 Collecting financial numbers from Alpha Vantage...")
    st.markdown(f'<div class="research-update">📊 Collecting financial numbers from Alpha Vantage...</div>', unsafe_allow_html=True)
    
    add_research_update("👔 Checking leadership profiles...")
    st.markdown(f'<div class="research-update">👔 Checking leadership profiles...</div>', unsafe_allow_html=True)
    
    add_research_update("📰 Gathering recent news and developments...")
    st.markdown(f'<div class="research-update">📰 Gathering recent news and developments...</div>', unsafe_allow_html=True)

    # Run research
    with st.spinner("🔍 Conducting deep research..."):
        result = run_research(company_name, focus_areas)
        st.session_state.research_data = result['data']

        # Add progress messages
        for msg in result['messages']:
            add_research_update(msg)
            st.markdown(f'<div class="research-update">{msg}</div>', unsafe_allow_html=True)

    # Check for conflicts
    conflicts = st.session_state.research_data.get('conflicts', [])
    if conflicts:
        conflict_msg = f"⚠️ Found {len(conflicts)} data conflicts — resolving with best available sources..."
        add_research_update(conflict_msg)
        st.markdown(f'<div class="research-update">{conflict_msg}</div>', unsafe_allow_html=True)

    # Generate account plan
    add_research_update("📝 Generating comprehensive account plan...")
    st.markdown(f'<div class="research-update">📝 Generating comprehensive account plan...</div>', unsafe_allow_html=True)

    with st.spinner("✍️ Writing account plan..."):
        plan_text = generate_account_plan(
            company_name,
            st.session_state.research_data,
            focus_areas
        )
        st.session_state.account_plan = {
            'text': plan_text,
            'company': company_name,
            'sections': parse_account_plan(plan_text)
        }

    add_research_update("✅ Account plan complete! Scroll down to view.")
    st.markdown(f'<div class="research-update">✅ Account plan complete! Scroll down to view.</div>', unsafe_allow_html=True)
    
    st.markdown("---")

# ============================================================
# SECTION 4: CHAT AREA (Natural Conversation)
# ============================================================

if st.session_state.account_plan and st.session_state.show_chat:
    st.subheader("💬 Chat with Assistant")
    
    st.markdown("""
    <div style="background-color: #e8f5e9; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1rem;">
    <p style="margin: 0; color: #2e7d32;"><b>💡 You can now ask follow-up questions:</b></p>
    <p style="margin: 0.5rem 0 0 0; color: #555; font-size: 0.9rem;">
    "Give me more details on the CEO" • "Update the SWOT opportunities section" • "Show me the financial risks"
    </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick action buttons
    st.markdown("**🚀 Quick Actions:**")
    qcol1, qcol2, qcol3, qcol4 = st.columns(4)
    
    with qcol1:
        if st.button("👔 CEO Details", use_container_width=True):
            add_chat_message("Tell me about the CEO and leadership team", sender="user")
            with st.spinner("🤔 Thinking..."):
                try:
                    response = chat_with_assistant("Tell me about the CEO and leadership team", 
                                                   st.session_state.account_plan['company'],
                                                   st.session_state.research_data,
                                                   st.session_state.user_persona)
                    add_chat_message(response, sender="ai")
                except Exception as e:
                    add_chat_message(f"Error: {str(e)}", sender="ai")
            st.rerun()
    
    with qcol2:
        if st.button("💰 Financials", use_container_width=True):
            add_chat_message("Show me key financial metrics", sender="user")
            with st.spinner("🤔 Thinking..."):
                try:
                    response = chat_with_assistant("Show me key financial metrics and revenue data", 
                                                   st.session_state.account_plan['company'],
                                                   st.session_state.research_data,
                                                   st.session_state.user_persona)
                    add_chat_message(response, sender="ai")
                except Exception as e:
                    add_chat_message(f"Error: {str(e)}", sender="ai")
            st.rerun()
    
    with qcol3:
        if st.button("📦 Products", use_container_width=True):
            add_chat_message("Tell me about their products and services", sender="user")
            with st.spinner("🤔 Thinking..."):
                try:
                    response = chat_with_assistant("Tell me about their main products and services", 
                                                   st.session_state.account_plan['company'],
                                                   st.session_state.research_data,
                                                   st.session_state.user_persona)
                    add_chat_message(response, sender="ai")
                except Exception as e:
                    add_chat_message(f"Error: {str(e)}", sender="ai")
            st.rerun()
    
    with qcol4:
        if st.button("⚠️ Risks", use_container_width=True):
            add_chat_message("What are the main risks and challenges?", sender="user")
            with st.spinner("🤔 Thinking..."):
                try:
                    response = chat_with_assistant("What are the main risks and challenges facing this company?", 
                                                   st.session_state.account_plan['company'],
                                                   st.session_state.research_data,
                                                   st.session_state.user_persona)
                    add_chat_message(response, sender="ai")
                except Exception as e:
                    add_chat_message(f"Error: {str(e)}", sender="ai")
            st.rerun()
    
    st.markdown("---")
    
    # Chat input
    user_question = st.text_input("💭 Ask me anything about this company:", placeholder="e.g., Tell me more about their products", key="chat_input")
    
    col1, col2, col3 = st.columns([1, 1, 3])
    with col1:
        if st.button("📤 Send", use_container_width=True):
            if user_question:
                add_chat_message(user_question, sender="user")
                
                # Generate AI response using LLM
                with st.spinner("🤔 Thinking..."):
                    try:
                        ai_response = chat_with_assistant(
                            user_question,
                            st.session_state.account_plan['company'],
                            st.session_state.research_data,
                            st.session_state.user_persona
                        )
                        add_chat_message(ai_response, sender="ai")
                    except Exception as e:
                        add_chat_message(f"Sorry, I encountered an error: {str(e)}", sender="ai")
                
                st.rerun()
    
    with col2:
        if st.button("🔍 Dig Deeper", use_container_width=True):
            if user_question:
                add_chat_message(user_question + " (deep dive)", sender="user")
                
                # Generate deeper response
                with st.spinner("🔍 Conducting deeper analysis..."):
                    try:
                        deeper_question = f"Provide an in-depth, comprehensive analysis: {user_question}"
                        ai_response = chat_with_assistant(
                            deeper_question,
                            st.session_state.account_plan['company'],
                            st.session_state.research_data,
                            "Deep-dive user"  # Force deep-dive mode
                        )
                        add_chat_message(ai_response, sender="ai")
                    except Exception as e:
                        add_chat_message(f"Sorry, I encountered an error: {str(e)}", sender="ai")
                
                st.rerun()
    
    # Display chat history
    if st.session_state.chat_history:
        st.markdown("#### 📜 Conversation History")
        for msg in st.session_state.chat_history:
            if msg['sender'] == 'user':
                st.markdown(f'<div class="user-message">👤 You: {msg["message"]}</div>', unsafe_allow_html=True)
            elif msg['sender'] == 'ai':
                st.markdown(f'<div class="ai-message">🤖 Assistant: {msg["message"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-message">{msg["message"]}</div>', unsafe_allow_html=True)

    st.markdown("---")

# ============================================================
# SECTION 5: GENERATED ACCOUNT PLAN
# ============================================================

if st.session_state.account_plan:
    st.subheader("📄 Account Plan")
    st.markdown(f"**Company:** {st.session_state.account_plan['company']} | **Generated:** {st.session_state.user_persona}")

    plan = st.session_state.account_plan
    sections = plan['sections']
    
    # Section numbers for structured display
    section_numbers = {
        'EXECUTIVE SUMMARY': '1',
        'COMPANY OVERVIEW': '2',
        'FINANCIAL SNAPSHOT': '3',
        'LEADERSHIP': '4',
        'PRODUCTS & SERVICES': '5',
        'RECENT NEWS': '6',
        'SWOT ANALYSIS': '7',
        'OPPORTUNITIES FOR ENGAGEMENT': '8',
        'RISKS / OBJECTIONS': '9',
        'NEXT STEPS': '10',
        'SOURCES & EVIDENCE': '11'
    }

    # Display each section with edit button
    for section_name, section_content in sections.items():
        section_num = section_numbers.get(section_name, '')
        with st.expander(f"📄 {section_num}. {section_name}", expanded=True):
            # Display section content
            st.markdown(section_content)

            # ============================================================
            # SECTION 6: EDIT SECTION CONTROLS
            # ============================================================
            
            st.markdown("---")
            col1, col2, col3 = st.columns([3, 1, 1])
            with col2:
                if st.button(f"✏️ Edit this section", key=f"edit_{section_name}", use_container_width=True):
                    st.session_state.editing_section = section_name
                    st.rerun()

            # If this section is being edited
            if st.session_state.editing_section == section_name:
                st.markdown("---")
                st.markdown("**Edit Instructions:**")

                edit_instructions = st.text_area(
                    "What would you like to change?",
                    placeholder="e.g., Add more details about AI products, Update financial data, Make it more concise",
                    key=f"edit_input_{section_name}",
                    height=100
                )

                col_a, col_b, col_c = st.columns([1, 1, 2])
                with col_a:
                    if st.button("💾 Apply Changes", key=f"apply_{section_name}"):
                        with st.spinner("Updating section..."):
                            updated_content = edit_section(
                                plan['company'],
                                section_name,
                                section_content,
                                edit_instructions,
                                st.session_state.research_data
                            )

                            # Update the section
                            st.session_state.account_plan['sections'][section_name] = updated_content

                            # Rebuild full text
                            full_text = '\n\n'.join(st.session_state.account_plan['sections'].values())
                            st.session_state.account_plan['text'] = full_text

                            st.session_state.editing_section = None
                            st.success(f"✅ {section_name} updated!")
                            st.rerun()

                with col_b:
                    if st.button("❌ Cancel", key=f"cancel_{section_name}"):
                        st.session_state.editing_section = None
                        st.rerun()

    st.markdown("---")

    # ============================================================
    # SECTION 7: EXPORT OPTIONS
    # ============================================================
    
    st.subheader("📥 Export Options")
    
    st.markdown("""
    <div style="background-color: #f5f5f5; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1rem;">
    <p style="margin: 0; color: #555;"><b>💾 Download your account plan in multiple formats</b></p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        # Download as text
        st.download_button(
            "📄 Download as Text",
            st.session_state.account_plan['text'],
            file_name=f"account_plan_{plan['company'].replace(' ', '_')}.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:
        # Download as markdown
        st.download_button(
            "📝 Download as Markdown",
            st.session_state.account_plan['text'],
            file_name=f"account_plan_{plan['company'].replace(' ', '_')}.md",
            mime="text/markdown",
            use_container_width=True
        )
    
    with col3:
        # Download as PDF (placeholder - would require PDF library)
        st.button("📕 Download as PDF", disabled=True, use_container_width=True, help="PDF export coming soon!")

# ============================================================
# FOOTER
# ============================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 0.85rem; padding: 2rem 0 1rem 0;">
    <p style="margin: 0.5rem 0;"><b>Company Research Assistant</b> | Built with Streamlit & Google Gemini 2.5</p>
    <p style="margin: 0.5rem 0;">📊 Data sources: Tavily Search • Alpha Vantage • Wikipedia • Google News</p>
    <p style="margin: 0.5rem 0; font-size: 0.8rem; color: #aaa;">Powered by Multi-Agent AI System with Agentic Workflow</p>
</div>
""", unsafe_allow_html=True)

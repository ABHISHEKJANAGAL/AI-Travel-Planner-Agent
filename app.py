import streamlit as st
import uuid
from datetime import date
from langchain_core.messages import HumanMessage

from main import app as travel_graph


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="TravelAI | Smart Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "trip_result" not in st.session_state:
    st.session_state.trip_result = None

if "trip_details" not in st.session_state:
    st.session_state.trip_details = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F8FC;
    color: #172033;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #101B2D;
}

[data-testid="stSidebar"] * {
    color: #E5EDF8 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #344258;
}

.main .block-container {
    padding: 2rem 3rem;
    max-width: 1450px;
}

/* HERO */

.hero {
    background:
        linear-gradient(
            90deg,
            rgba(10, 35, 55, 0.90),
            rgba(10, 50, 65, 0.45)
        ),
        url("https://images.unsplash.com/photo-1501785888041-af3ef285b470");

    background-size: cover;
    background-position: center;

    padding: 65px 45px;
    border-radius: 22px;
    color: white;
    margin-bottom: 30px;

    min-height: 280px;

    display: flex;
    flex-direction: column;
    justify-content: center;
}

.hero h1 {
    font-size: 40px;
    font-weight: 800;
    color: white;
    margin-bottom: 12px;
}

.hero p {
    color: #D8EAF2;
    font-size: 16px;
}

/* SECTION */

.section-heading {
    font-size: 25px;
    font-weight: 800;
    color: #172033;
    margin-top: 25px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #718096;
    font-size: 14px;
    margin-bottom: 22px;
}

/* FEATURE CARDS */

.feature-card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #E5EAF1;
    min-height: 150px;
    box-shadow: 0 4px 15px rgba(20, 40, 70, 0.04);
}

.feature-card h3 {
    color: #173B57;
    font-size: 18px;
    font-weight: 700;
}

.feature-card p {
    color: #718096;
    font-size: 14px;
}

/* RESULT CARD */

.result-card {
    background: white;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #E5EAF1;
    margin-bottom: 15px;
    box-shadow: 0 4px 15px rgba(20, 40, 70, 0.04);
}

.result-card h3 {
    color: #126782;
}

/* BUTTON */

.stButton > button {
    background: #087E8B;
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #075E68;
    color: white;
    border: none;
}

/* INPUTS */

.stTextInput input,
.stDateInput input,
.stNumberInput input {
    border-radius: 9px;
}

div[data-baseweb="select"] > div {
    border-radius: 9px;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
}

.stTabs [data-baseweb="tab"] {
    font-weight: 700;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #8A96A8;
    font-size: 12px;
    padding: 30px;
}

/* FORM LABELS */

[data-testid="stWidgetLabel"] p {
    color: #172033 !important;
    font-weight: 700 !important;
    font-size: 14px !important;
}

/* TEXT INPUT */

.stTextInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #D5DEE9 !important;
    border-radius: 10px !important;
}

/* DATE INPUT */

.stDateInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #D5DEE9 !important;
}

/* NUMBER INPUT */

.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

/* SELECT BOX */

div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border-color: #D5DEE9 !important;
}

/* MULTISELECT */

div[data-baseweb="select"] span {
    color: #172033 !important;
}

/* SLIDER */

[data-testid="stSlider"] {
    color: #087E8B !important;
}

/* FORM BACKGROUND */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px;
    border-color: #E1E8F0 !important;
}

/* PLACEHOLDER */

.stTextInput input::placeholder {
    color: #94A3B8 !important;
}

/* TRAVEL RESULT CARDS */

.travel-result {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 25px;
    margin: 12px 0;
    box-shadow: 0 5px 18px rgba(20, 40, 70, 0.05);
}

.travel-result h3 {
    color: #087E8B;
    font-size: 21px;
    margin-bottom: 15px;
}

.travel-result p {
    color: #475569;
    line-height: 1.8;
}

.result-heading {
    color: #173B57;
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 15px;
}
/* AI CHAT TEXT VISIBILITY */
div[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) p {
    color: #172033 !important;
    font-size: 16px !important;
    line-height: 1.7 !important;
}

/* CHAT INPUT */
.stTextInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
}

/* SEND BUTTON */
.stFormSubmitButton button {
    background-color: #087E8B !important;
    color: white !important;
    border-radius: 10px !important;
    min-width: 110px !important;
    font-weight: 700 !important;
}

/* FORCE DARK TEXT IN ALL CHAT MESSAGES */
[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

/* CHAT MESSAGE TEXT */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] span,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong {
    color: #172033 !important;
    opacity: 1 !important;
}

/* CHAT INPUT TEXT */
[data-testid="stChatInput"] textarea {
    color: #172033 !important;
    background-color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("# ✈️ TravelAI")

    st.caption("YOUR PERSONAL TRAVEL COMPANION")

    st.divider()

    page = st.radio(
        "MENU",
        [
            "Home",
            "My Trips",
            "AI Assistant"
        ],
        format_func=lambda x: {
            "Home": "🏠  Home",
            "My Trips": "🗺️  My Trips",
            "AI Assistant": "🤖  AI Assistant"
        }[x],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Your Travel Partner")

    st.caption(
        "Discover destinations, find flights, "
        "explore hotels and create personalized itineraries."
    )

    st.divider()

    st.markdown("### POWERED BY")

    st.caption("◈ LangGraph")
    st.caption("◈ Groq LLM")
    st.caption("◈ Tavily Search")
    st.caption("◈ PostgreSQL")

    st.markdown("---")

    st.caption("TravelAI © 2026")


# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    # HERO SECTION

    st.markdown("""
    <div class="hero">
        <h1>Your Next Adventure Starts Here 🌍</h1>
        <p>
        Explore new destinations, discover amazing stays
        and let AI create your perfect travel experience.
        </p>
    </div>
    """, unsafe_allow_html=True)


    # TRIP PLANNER

    st.markdown(
        '<div class="section-heading">Plan Your Journey</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Tell us where you want to go. Your AI travel agent will handle the planning.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            source = st.text_input(
                "📍 From",
                placeholder="Enter departure city"
            )

        with col2:

            destination = st.text_input(
                "🌎 Destination",
                placeholder="Where do you want to go?"
            )

        col3, col4, col5 = st.columns(3)

        with col3:

            departure_date = st.date_input(
                "📅 Departure Date",
                value=date.today()
            )

        with col4:

            travellers = st.number_input(
                "👥 Travellers",
                min_value=1,
                max_value=20,
                value=2
            )

        with col5:

            budget = st.selectbox(
                "💰 Travel Budget",
                ["Budget", "Standard", "Luxury"]
            )

        col6, col7 = st.columns(2)

        with col6:

            days = st.slider(
                "🗓️ Trip Duration",
                min_value=1,
                max_value=30,
                value=5
            )

        with col7:

            interests = st.multiselect(
                "❤️ Your Interests",
                [
                    "Adventure",
                    "Nature",
                    "Beaches",
                    "Historical Places",
                    "Shopping",
                    "Food",
                    "Relaxation"
                ],
                default=["Nature", "Adventure"]
            )

        st.write("")

        plan_trip = st.button(
            "✈️  Generate My Travel Plan",
            use_container_width=True
        )


    # =================================================
    # BACKEND CONNECTION
    # =================================================

    if plan_trip:

        if not source.strip() or not destination.strip():

            st.error("Please enter both departure and destination cities.")

        elif source.strip().lower() == destination.strip().lower():

            st.error("Departure and destination must be different.")

        else:

            user_query = f"""
            Plan a complete trip with these details:

            Departure City: {source}
            Destination: {destination}
            Departure Date: {departure_date}
            Travellers: {travellers}
            Budget: {budget}
            Duration: {days} days
            Interests: {', '.join(interests)}
            """

            initial_state = {
                "messages": [
                    HumanMessage(content=user_query)
                ],
                "user_query": user_query,
                "flight_results": "",
                "hotel_results": "",
                "itinerary": "",
                "llm_calls": 0
            }

            config = {
                "configurable": {
                    "thread_id": st.session_state.thread_id
                }
            }

            try:

                with st.spinner(
                    "🌍 Your AI travel agent is preparing your journey..."
                ):

                    result = travel_graph.invoke(
                        initial_state,
                        config=config
                    )

                    st.session_state.trip_result = result

                    st.session_state.trip_details = {
                        "source": source,
                        "destination": destination,
                        "date": str(departure_date),
                        "travellers": travellers,
                        "budget": budget,
                        "days": days
                    }

                st.success("Your travel plan is ready!")

            except Exception as e:

                st.error(f"Travel planning failed: {str(e)}")


    # =================================================
    # TRAVEL RESULTS
    # =================================================
# =================================================
# TRAVEL RESULTS
# =================================================

if st.session_state.trip_result:

    result = st.session_state.trip_result
    details = st.session_state.trip_details

    st.divider()

    st.markdown(
        '<div class="result-heading">Your Travel Experience ✨</div>',
        unsafe_allow_html=True
    )

    # Trip Summary

    st.markdown(f"""
    <div class="travel-result">
        <h3>📍 {details['source']} → {details['destination']}</h3>
        <p>
        📅 {details['date']} &nbsp; | &nbsp;
        👥 {details['travellers']} Travellers &nbsp; | &nbsp;
        🗓️ {details['days']} Days
        </p>
        <p>💰 Budget: {details['budget']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Result Tabs

    tab1, tab2, tab3, tab4 = st.tabs([
        "✈️ Flights",
        "🏨 Hotels",
        "🗺️ Itinerary",
        "🤖 Final Plan"
    ])

    with tab1:

        st.markdown("### Available Flight Information")

        with st.container(border=True):

            st.markdown("✈️ Flight Search Results")

            st.write(
                result.get(
                    "flight_results",
                    "No flight information available."
                )
            )

    with tab2:

        st.markdown("### Hotel Recommendations")

        with st.container(border=True):

            st.markdown("🏨 Hotel Search Results")

            st.write(
                result.get(
                    "hotel_results",
                    "No hotel information available."
                )
            )

    with tab3:

        st.markdown("### Your Personalized Itinerary")

        with st.container(border=True):

            st.markdown("🗺️ Day-wise Travel Plan")

            st.markdown(
                result.get(
                    "itinerary",
                    "No itinerary available."
                )
            )

    with tab4:

        st.markdown("### Your Complete Travel Plan")

        with st.container(border=True):

            final_messages = result.get("messages", [])

            if final_messages:

                st.markdown(final_messages[-1].content)

        st.caption(
            f"Total LLM Calls: {result.get('llm_calls', 0)}"
        )


    # =================================================
    # FEATURES
    # =================================================

    st.divider()

    st.markdown(
        '<div class="section-heading">Everything You Need for Your Trip</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Your AI travel assistant takes care of the planning.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>✈️ Smart Flight Search</h3>
            <p>
            Discover flight options for your
            upcoming journey.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>🏨 Hotel Discovery</h3>
            <p>
            Find suitable accommodation
            for your travel preferences.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="feature-card">
            <h3>🗺️ AI Itinerary</h3>
            <p>
            Get personalized travel plans
            generated by your AI agent.
            </p>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# MY TRIPS PAGE
# =====================================================

elif page == "My Trips":

    st.markdown(
        '<div class="section-heading">My Travel History 🗺️</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Your latest planned journey.'
        '</div>',
        unsafe_allow_html=True
    )

    if st.session_state.trip_result:

        details = st.session_state.trip_details

        st.markdown(
            f"""
            <div class="result-card">
                <h3>📍 {details['source']} → {details['destination']}</h3>
                <p>📅 {details['date']}</p>
                <p>👥 {details['travellers']} Travellers</p>
                <p>🗓️ {details['days']} Days</p>
                <p>💰 {details['budget']} Budget</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("View Complete Travel Plan"):

            st.session_state.show_trip = True

        if st.session_state.get("show_trip", False):

            st.markdown(
                st.session_state.trip_result["messages"][-1].content
            )

    else:

        st.info("No trips planned yet. Start planning your first adventure!")



# =====================================================
# AI ASSISTANT PAGE
# =====================================================

elif page == "AI Assistant":

    st.markdown(
        '<div class="section-heading">Your AI Travel Assistant 🤖</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Have a conversation with your personal travel planner.'
        '</div>',
        unsafe_allow_html=True
    )

    # Welcome message
    if not st.session_state.chat_history:

        st.markdown("""
        <div class="feature-card">
            <h3>👋 Hello, Traveller!</h3>
            <p>
            I'm your personal AI travel assistant.
            Ask me anything about your next adventure!
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Display chat history
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    user_message = st.chat_input(
        "Ask me about your next trip..."
    )

    if user_message:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.markdown(user_message)

        with st.chat_message("assistant"):

            with st.spinner("Planning your trip..."):

                try:

                    initial_state = {
                        "messages": [HumanMessage(content=user_message)],
                        "user_query": user_message,
                        "flight_results": "",
                        "hotel_results": "",
                        "itinerary": "",
                        "llm_calls": 0
                    }

                    config = {
                        "configurable": {
                            "thread_id": str(uuid.uuid4())
                        }
                    }

                    result = travel_graph.invoke(
                        initial_state,
                        config=config
                    )

                    answer = result["messages"][-1].content

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.error(f"Error: {str(e)}")

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    Made with ❤️ using LangGraph, Groq and Streamlit
    <br><br>
    TravelAI © 2026
</div>
""", unsafe_allow_html=True)
from pathlib import Path
import streamlit as st
import requests

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

st.set_page_config(
    page_title="SR AI Agent Studio | AI Agents for Business Growth",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Noto+Sans+Telugu:wght@400;500;600;700&display=swap');
:root { --navy:#071B3B; --blue:#246BFD; --cyan:#43C6D9; --ink:#14233D; --muted:#64748B; }
html, body, [class*="css"] { font-family:'DM Sans','Noto Sans Telugu',sans-serif; }
.stApp { background:linear-gradient(180deg,#F5F8FF 0%,#FFFFFF 48%,#F4F8FF 100%); color:var(--ink); }
.block-container { max-width:1240px; padding-top:1.2rem; padding-bottom:3rem; }
.hero { background:linear-gradient(120deg,#061735 0%,#103A78 62%,#176D9B 100%);
        border-radius:28px; padding:54px 48px; color:white; position:relative; overflow:hidden; }
.hero h1 { color:white; font-size:clamp(2.3rem,5vw,4.2rem); line-height:1.08; margin:0 0 14px 0; font-weight:800; }
.hero p { color:#E4EEFF; font-size:1.08rem; line-height:1.7; max-width:800px; }
.eyebrow { color:#A8DFFF; font-weight:700; letter-spacing:2px; text-transform:uppercase; font-size:.82rem; }
.pill { display:inline-block; background:#EAF1FF; color:#1747A6; padding:7px 13px; border-radius:30px; font-weight:700; font-size:.82rem; margin:4px 5px 4px 0; }
.section-title { font-size:2rem; font-weight:800; color:#0A2147; margin-bottom:4px; }
.section-sub { color:#64748B; margin-bottom:22px; }
.feature-card { background:white; border:1px solid #E7ECF5; border-radius:18px; padding:22px; height:100%; box-shadow:0 8px 24px rgba(18,48,92,.05); }
.feature-card h3 { color:#102B56; font-size:1.12rem; margin:8px 0; }
.feature-card p { color:#64748B; line-height:1.55; font-size:.95rem; }
.biz-card { background:white; border:1px solid #E7ECF5; border-radius:18px; overflow:hidden; box-shadow:0 8px 24px rgba(18,48,92,.06); height:100%; }
.biz-copy { padding:16px 18px 20px; }
.biz-copy h3 { color:#102B56; margin:0 0 7px 0; font-size:1.1rem; }
.biz-copy p { color:#64748B; margin:0; font-size:.92rem; line-height:1.5; }
.quote { color:#1D4ED8; font-weight:700; font-size:.82rem; margin-top:12px; }
.step { background:#F0F5FF; border-left:4px solid #246BFD; border-radius:12px; padding:16px; height:100%; }
.footer { background:#071B3B; color:#DCE8FF; border-radius:20px; padding:28px; text-align:center; }
div.stButton > button { background:linear-gradient(90deg,#246BFD,#168DBB); color:white; border:0; border-radius:12px; padding:.65rem 1.2rem; font-weight:700; }
div.stButton > button:hover { color:white; border:0; filter:brightness(1.07); }
a { color:#246BFD !important; }
</style>
""", unsafe_allow_html=True)

def bilingual(en, te):
    st.markdown(f"<div style='line-height:1.65'>{en}<br><span style='color:#64748B;font-family:Noto Sans Telugu,sans-serif'>{te}</span></div>", unsafe_allow_html=True)

# ---------- Header ----------
h1, h2 = st.columns([3, 1])
with h1:
    st.markdown("### 🤖 SR AI Agent Studio")
    st.caption("AI Agents • Smart Automation • Business Growth")
with h2:
    st.markdown("<div style='text-align:right;padding-top:12px'><span class='pill'>తెలుగు + English</span></div>", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">Your business. Smarter with AI.</div>
  <h1>Work Less.<br>Grow More with AI Agents.</h1>
  <p>We build custom AI agents that handle repetitive work, respond to enquiries, follow up with leads and support your customers — so you can focus on growing your business.</p>
  <p style="font-family:'Noto Sans Telugu',sans-serif;font-size:1rem">మీ బిజినెస్‌లో మళ్లీ మళ్లీ చేసే పనులను AI ఏజెంట్స్‌తో సులభం చేసి, కస్టమర్లకు వేగంగా స్పందించి, బిజినెస్ గ్రోత్‌పై మీరు దృష్టి పెట్టేలా సహాయం చేస్తాము.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
c1, c2, c3 = st.columns(3)
for col, number, label, tel in [
    (c1, "24/7", "Customer support", "కస్టమర్లకు ఎప్పుడైనా స్పందన"),
    (c2, "Less", "Repetitive manual work", "రిపిటేటివ్ పనులు తగ్గింపు"),
    (c3, "More", "Time for business growth", "బిజినెస్ గ్రోత్‌కు ఎక్కువ సమయం"),
]:
    with col:
        st.markdown(f"""<div class="feature-card" style="text-align:center">
        <div style="font-size:2rem;font-weight:800;color:#246BFD">{number}</div>
        <h3>{label}</h3><p style="font-family:'Noto Sans Telugu',sans-serif">{tel}</p></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("<div class='section-title'>What We Build | మేము రూపొందించే AI ఏజెంట్స్</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Practical AI solutions designed around your business workflow. మీ బిజినెస్ అవసరాలకు అనుగుణంగా ప్రత్యేక ఏజెంట్స్.</div>", unsafe_allow_html=True)

services = [
    ("💬", "Enquiry Agents", "Answer FAQs, collect customer details and route enquiries to your team.", "ఎంక్వైరీలకు సమాధానాలు, కస్టమర్ వివరాల సేకరణ."),
    ("🎯", "Lead Follow-up Agents", "Follow up with leads, share updates and help reduce missed opportunities.", "లీడ్స్‌కు సమయానికి ఫాలో-అప్ చేసి అవకాశాలు మిస్ కాకుండా సహాయం."),
    ("🎙️", "Voice Agents", "Handle incoming calls, answer common questions and capture callback requests.", "ఫోన్ కాల్స్‌కు స్పందించి వివరాలు నమోదు చేయడం."),
    ("📱", "Social Media Agents", "Support content planning, captions, comment replies and enquiry handover.", "కంటెంట్ ఐడియాలు, క్యాప్షన్స్, కామెంట్స్‌కు సహాయం."),
    ("⚙️", "Workflow Automation", "Connect tools and automate repetitive admin tasks and notifications.", "వేర్వేరు టూల్స్‌ను కలిపి మాన్యువల్ పనులు ఆటోమేట్ చేయడం."),
    ("📅", "Booking Agents", "Collect booking requests, check required details and send confirmations after approval.", "అపాయింట్‌మెంట్/బుకింగ్ అభ్యర్థనలు సేకరించడం."),
]
cols = st.columns(3)
for i, (emoji, title, desc, tel) in enumerate(services):
    with cols[i % 3]:
        st.markdown(f"""<div class="feature-card">
        <div style="font-size:1.8rem">{emoji}</div><h3>{title}</h3>
        <p>{desc}</p><p style="font-family:'Noto Sans Telugu',sans-serif">{tel}</p></div>""", unsafe_allow_html=True)
        st.write("")

st.markdown("<div class='section-title'>AI Agents for Different Businesses</div>", unsafe_allow_html=True)
st.markdown("<div class='section-sub'>Five sample business use cases — not customer testimonials. మీ బిజినెస్‌కు తగ్గట్టు ఏజెంట్స్‌ను కస్టమైజ్ చేస్తాము.</div>", unsafe_allow_html=True)

businesses = [
    ("bakery.png", "Bakery", "Order enquiry agent, custom-cake request collection and order-status updates.", "ఆర్డర్ వివరాలు, కేక్ ఎంక్వైరీలు, ఆర్డర్ స్టేటస్ అప్‌డేట్స్."),
    ("fashion_store.png", "Clothing & Boutique", "Product FAQs, size and availability enquiries, and customer follow-ups.", "ప్రొడక్ట్ వివరాలు, సైజ్/స్టాక్ ఎంక్వైరీలు, ఫాలో-అప్స్."),
    ("real_estate.png", "Real Estate", "Capture buyer requirements, qualify leads and collect site-visit requests.", "కొనుగోలుదారుల అవసరాలు, లీడ్ వివరాలు, సైట్ విజిట్ అభ్యర్థనలు."),
    ("gym.png", "Gym & Fitness", "Membership enquiries, trial-session requests and renewal reminders.", "మెంబర్‌షిప్ ఎంక్వైరీలు, ట్రయల్ సెషన్, రెన్యూవల్ రిమైండర్స్."),
    ("clinic.png", "Clinic", "Appointment enquiries, basic FAQs and reminder workflows.", "అపాయింట్‌మెంట్ ఎంక్వైరీలు, సాధారణ ప్రశ్నలు, రిమైండర్స్."),
]
cols = st.columns(5, gap="medium")
for i, (img, name, en, te) in enumerate(businesses):
    with cols[i]:
        st.markdown("<div class='biz-card'>", unsafe_allow_html=True)
        st.image(str(ASSETS / img), use_container_width=True)
        st.markdown(f"""<div class="biz-copy"><h3>{name}</h3><p>{en}</p>
        <p style="font-family:'Noto Sans Telugu',sans-serif;margin-top:8px">{te}</p>
        <div class="quote">✦ Sample use case</div></div></div>""", unsafe_allow_html=True)
        st.write("")

st.markdown("<div class='section-title'>How It Works | మా విధానం</div>", unsafe_allow_html=True)
steps = [
    ("01", "Understand", "మీ బిజినెస్ అవసరాలు తెలుసుకుంటాము."),
    ("02", "Design", "మీ వర్క్‌ఫ్లోకు సరిపోయే ఏజెంట్ డిజైన్ చేస్తాము."),
    ("03", "Build & Test", "ఏజెంట్‌ను రూపొందించి టెస్ట్ చేస్తాము."),
    ("04", "Launch & Support", "మీ టీమ్‌తో సెటప్ చేసి సపోర్ట్ అందిస్తాము."),
]
cols = st.columns(4)
for col, (n, title, tel) in zip(cols, steps):
    with col:
        st.markdown(f"""<div class="step"><div style="font-size:1.5rem;font-weight:800;color:#246BFD">{n}</div>
        <b>{title}</b><p style="color:#64748B;font-family:'Noto Sans Telugu',sans-serif;margin:7px 0 0">{tel}</p></div>""", unsafe_allow_html=True)

st.write("")
st.markdown("<div class='section-title'>Let's Build Your AI Agent</div>", unsafe_allow_html=True)
bilingual("Tell us a little about your business. We’ll get in touch to understand your requirements.",
          "మీ బిజినెస్ వివరాలు పంపండి. మీ అవసరాలను తెలుసుకుని సంప్రదిస్తాము.")
with st.form("enquiry_form", clear_on_submit=True):
    left, right = st.columns(2)
    with left:
        name = st.text_input("Your name / మీ పేరు *")
        business_name = st.text_input("Business name / బిజినెస్ పేరు")
        business_type = st.selectbox("Business type / బిజినెస్ రకం",
            ["Select", "Bakery / Food", "Clothing / Boutique", "Real Estate", "Gym / Fitness", "Clinic / Healthcare", "Education", "Retail", "Other"])
    with right:
        phone = st.text_input("Phone / WhatsApp number *")
        email = st.text_input("Email (optional)")
        agent_type = st.selectbox("What do you need? / ఏజెంట్ అవసరం",
            ["Not sure — guide me", "Enquiry Agent", "Lead Follow-up Agent", "Voice Agent", "Social Media Agent", "Booking Agent", "Workflow Automation", "Custom AI Agent"])
    details = st.text_area("What tasks would you like to automate? / ఏ పనులు ఆటోమేట్ చేయాలి?", height=100)
    consent = st.checkbox("I agree to be contacted about this enquiry. / ఈ ఎంక్వైరీ గురించి నన్ను సంప్రదించడానికి అంగీకరిస్తున్నాను.")
    submitted = st.form_submit_button("Send Enquiry / వివరాలు పంపండి", use_container_width=True)

    if submitted:
        if not name.strip() or not phone.strip():
            st.error("Please enter your name and phone number. / మీ పేరు, ఫోన్ నంబర్ ఇవ్వండి.")
        elif not consent:
            st.error("Please provide consent before submitting. / సబ్మిట్ చేయడానికి అంగీకారం అవసరం.")
        else:
            payload = {
                "name": name.strip(), "business_name": business_name.strip(),
                "business_type": business_type, "phone": phone.strip(),
                "email": email.strip(), "agent_type": agent_type,
                "details": details.strip(), "consent": True
            }
            webhook_url = st.secrets.get("ENQUIRY_WEBHOOK_URL", "")
            if webhook_url:
                try:
                    response = requests.post(webhook_url, json=payload, timeout=20)
                    response.raise_for_status()
                    st.success("Thank you! Your enquiry has been submitted. / ధన్యవాదాలు! మీ వివరాలు పంపబడ్డాయి.")
                except requests.RequestException:
                    st.error("Submission failed. Please try again or contact us directly. / పంపడంలో సమస్య. మళ్లీ ప్రయత్నించండి.")
            else:
                st.success("Your details are validated. Add ENQUIRY_WEBHOOK_URL in Streamlit secrets to receive enquiries automatically. / ఆటోమేటిక్ ఎంక్వైరీల కోసం Streamlit secrets లో webhook URL జోడించండి.")
                st.info("No enquiry was sent to a server yet. Configure the webhook before publishing the live form.")

st.markdown("""
<div class="footer">
  <h2 style="color:white;margin-bottom:8px">SR AI Agent Studio</h2>
  <p>Smart AI Agents. Simple Workflows. Stronger Business Growth.</p>
  <p style="font-family:'Noto Sans Telugu',sans-serif">మీ బిజినెస్‌కు స్మార్ట్ AI సపోర్ట్.</p>
  <small>© 2026 SR AI Agent Studio. All rights reserved.</small>
</div>
""", unsafe_allow_html=True)

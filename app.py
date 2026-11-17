
import streamlit as st
from src.workflow import build_workflow

st.set_page_config(
    page_title="Agri Advisory System",
    page_icon="🌱",
    layout="wide"
)

# ---------- HEADER ----------
st.title("🌱 Multi-Agent Agricultural Advisory System")
st.caption("Intelligent farm analysis powered by four specialized agents.")

st.divider()

# ---------- SIDEBAR ----------
st.sidebar.title("🌾 Farm Configuration")
st.sidebar.caption("Enter your farm's soil and weather conditions.")

with st.sidebar.expander("🧪 Soil Parameters", expanded=True):
    nitrogen = st.number_input("Nitrogen (N)", 0.0, 300.0, 90.0)
    phosphorus = st.number_input("Phosphorus (P)", 0.0, 200.0, 45.0)
    potassium = st.number_input("Potassium (K)", 0.0, 300.0, 60.0)
    soil_ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)

with st.sidebar.expander("🌦️ Weather Parameters", expanded=True):
    temperature = st.number_input("Temperature (°C)", -10.0, 60.0, 28.0)
    humidity = st.number_input("Humidity (%)", 0.0, 100.0, 65.0)
    rainfall = st.number_input("Rainfall (mm)", 0.0, 1000.0, 120.0)

st.sidebar.divider()
generate = st.sidebar.button(
    "🚀 Generate Advisory",
    type="primary",
    use_container_width=True
)


#
# ---------- MAIN DASHBOARD ----------
st.subheader("📊 Farm Condition Overview")





# ---------- MAIN DASHBOARD ----------
st.subheader("📊 Farm Condition Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🧪 Soil pH", f"{soil_ph:.2f}")

with col2:
    st.metric("🌡️ Temperature", f"{temperature:.1f} °C")

with col3:
    st.metric("💧 Humidity", f"{humidity:.1f}%")

with col4:
    st.metric("🌧️ Rainfall", f"{rainfall:.1f} mm")

st.divider()





# ---------- WORKFLOW EXECUTION ----------

# Initialize session state
if "advisory_result" not in st.session_state:
    st.session_state.advisory_result = None

if "approval_status" not in st.session_state:
    st.session_state.approval_status = "Not Generated"


# Generate advisory
if generate:

    initial_state = {
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "soil_ph": soil_ph,
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall,
        "agent_logs": [],
        "errors": []
    }

    try:
        with st.spinner("🤖 Agents are analyzing your farm..."):
            workflow = build_workflow()
            result = workflow.invoke(initial_state)

        st.session_state.advisory_result = result
        st.session_state.approval_status = "Pending"

    except Exception as error:
        st.error(f"Workflow execution failed: {error}")


# Display generated results
result = st.session_state.advisory_result


if result is not None:

    # Workflow status and error reporting
    if result.get("errors"):

        st.error("⚠️ Workflow failed. Advisory cannot be approved.")

        st.subheader("Error Details")

        for error in result["errors"]:
            st.warning(error)

        with st.expander("🤖 Agent Execution Logs", expanded=True):
            for log in result.get("agent_logs", []):
                st.write(f"❌ {log}")

        st.stop()

    else:
        st.success("✅ All agents executed successfully!")




    # Crop recommendations
    st.subheader("🌱 Recommended Crops")

    crops = result["crop_recommendations"]
    crop_columns = st.columns(min(len(crops), 3))

    for index, crop in enumerate(crops):
        with crop_columns[index % len(crop_columns)]:
            with st.container(border=True):
                st.markdown(f"### 🌾 {crop}")
                st.caption(
                    "Potentially suitable under current demonstration rules."
                )

    st.divider()

    # Final advisory
    st.subheader("📋 Agricultural Advisory")
    st.info(result["final_advisory"])

    # Soil analysis
    with st.expander("🧪 Detailed Soil Analysis"):
        soil = result["soil_analysis"]

        a, b, c, d = st.columns(4)
        a.metric("Nitrogen", soil["nitrogen"])
        b.metric("Phosphorus", soil["phosphorus"])
        c.metric("Potassium", soil["potassium"])
        d.metric("Soil pH", soil["soil_ph"])

        for item in soil["recommendations"]:
            st.write(f"• {item}")

    # Weather analysis
    with st.expander("🌦️ Detailed Weather Analysis"):
        weather = result["weather_analysis"]

        a, b, c = st.columns(3)
        a.metric("Temperature", f"{weather['temperature']} °C")
        b.metric("Humidity", f"{weather['humidity']}%")
        c.metric("Rainfall", f"{weather['rainfall']} mm")

        for item in weather["recommendations"]:
            st.write(f"• {item}")

    # Agent execution logs
    with st.expander("🤖 Agent Execution Logs", expanded=True):
        for index, log in enumerate(result["agent_logs"], start=1):
            st.write(f"**{index}.** {log}")

    st.divider()


   
    # Human approval
    st.subheader("👤 Human Review & Approval")

    st.write("Review the agricultural advisory before approving it.")

    if st.session_state.approval_status == "Pending":

        st.warning("⏳ Awaiting human approval.")

        approve_col, reject_col = st.columns(2)

        with approve_col:
            if st.button(
                "✅ Approve Advisory",
                type="primary",
                use_container_width=True
            ):
                st.session_state.advisory_result["approved"] = True
                st.session_state.advisory_result["requires_approval"] = False

                st.session_state.advisory_result["agent_logs"].append(
                    "Human reviewer approved the agricultural advisory."
                )

                st.session_state.approval_status = "Approved"
                st.rerun()

        with reject_col:
            if st.button(
                "❌ Reject Advisory",
                use_container_width=True
            ):
                st.session_state.advisory_result["approved"] = False
                st.session_state.advisory_result["requires_approval"] = False

                st.session_state.advisory_result["agent_logs"].append(
                    "Human reviewer rejected the agricultural advisory."
                )

                st.session_state.approval_status = "Rejected"
                st.rerun()

    elif st.session_state.approval_status == "Approved":

        st.success("✅ Advisory approved by the human reviewer.")

        st.download_button(
            label="📥 Download Approved Advisory",
            data=result["final_advisory"],
            file_name="approved_agricultural_advisory.txt",
            mime="text/plain"
        )

    elif st.session_state.approval_status == "Rejected":

        st.error("❌ Advisory rejected by the human reviewer.")

        st.info(
            "The advisory has not been approved. "
            "Generate a new advisory if you want to review another result."
        )


# ---------- FOOTER ----------
st.divider()

st.caption(
    "Multi-Agent Agricultural Advisory System | "
    "Demonstration project using rule-based agricultural analysis."
)

st.caption(
    "Recommendations are simplified demonstrations and should not "
    "replace advice from qualified agricultural experts."
)

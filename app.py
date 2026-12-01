import time
import streamlit as st
from modules.retrospective_coach import analyze_retrospective
from services.database_service import (create_tables,save_retrospective,get_all_retrospectives)
from services.pattern_service import detect_recurring_issues
from services.pattern_service import analyze_historical_patterns
from services.database_service import create_action_table
from services.database_service import (save_action,get_all_actions,update_action_status)
from services.action_effectiveness_service import (analyze_action_effectiveness)
from services.recommendation_validator import validate_recommendation


# Page configuration
st.set_page_config(page_title="AI Scrum Master Toolkit",page_icon="🚀",layout="wide")

# Initialize the database
create_tables()
create_action_table()

# Application heading
st.title("🚀 AI Scrum Master Toolkit")

st.subheader("AI Retrospective Coach")

st.write("Analyze Sprint Retrospective feedback and generate actionable continuous improvement recommendations.")

st.divider()

# Input section
st.markdown("### Enter Sprint Retrospective Feedback")

sprint_name = st.text_input("Sprint Name",placeholder="Example: Sprint 1")

went_well = st.text_area("What went well?",placeholder="Example: Requirements were clear...")

improvements = st.text_area("What didn't go well?",placeholder="Example: Code reviews took too long...")

suggestions = st.text_area("Suggestions for improvement?",placeholder="Example: Start code reviews earlier...")

# start = time.perf_counter()

# Analyze button
if st.button("Analyze Retrospective", type="primary"):

    if not went_well.strip() and not improvements.strip() and not suggestions.strip():
        st.warning("Please enter some retrospective feedback.")

    else:

        retrospective_data = f"""
        What went well:
        {went_well}

        What did not go well:
        {improvements}

        Suggestions:
        {suggestions}
        """

        with st.spinner("AI Scrum Master is analyzing the retrospective..."):

            try:
                result = analyze_retrospective(retrospective_data)

                # Save retrospective in SQLite
                save_retrospective(
                    sprint_name=sprint_name.strip() or "Unnamed Sprint",
                    went_well=went_well,
                    improvements=improvements,
                    suggestions=suggestions,
                    ai_analysis=result)

                st.success("Analysis completed and saved successfully!")
                st.markdown("### AI Retrospective Analysis")
                st.markdown(result)

            except Exception as e:
                st.error(f"Analysis failed: {e}")

# total = sum(range(10_000_000))
# end = time.perf_counter()
# print(f"Elapsed time: {end - start:.6f} seconds")

# Retrospective History section

st.divider()

st.subheader("📚 Retrospective History")
records = get_all_retrospectives()

if records:

    for record in records:

        retrospective_id = record[0]
        sprint_name = record[1]
        created_at = record[6]

        with st.expander(f"{sprint_name} | {created_at}"):

            st.write("**What went well:**")
            st.write(record[2])

            st.write("**Improvement areas:**")
            st.write(record[3])

            st.write("**Suggestions:**")
            st.write(record[4])

            st.write("**AI Analysis:**")
            st.markdown(record[5])

else:
    st.info("No retrospective records available yet.")


# Recurring Issue Detection

st.divider()

st.subheader("🔍 Cross-Sprint Pattern Detection")

recurring_issues = detect_recurring_issues()

if recurring_issues:

    for item in recurring_issues:
        with st.expander(f"{item['issue']} - {item['occurrences']} Sprints"):

            st.write("**Affected Sprints:**")
            for sprint in item["sprints"]:
                st.write(f"- {sprint}")

else:
    st.info("No recurring issues detected across historical retrospectives.")



# AI historical analysis
st.divider()

st.subheader("🧠 AI Historical Retrospective Insights")

if st.button("Generate Historical Insights"):

    with st.spinner("AI Scrum Master is analyzing historical Sprint patterns..."):

        try:
            historical_analysis = analyze_historical_patterns()
            st.markdown("### Historical Analysis")
            st.markdown(historical_analysis)

        except Exception as e:
            st.error(f"Historical analysis failed: {e}")




# Action Tracking section to the dashboard
st.divider()

st.header("📋 Retrospective Action Tracking")

st.subheader("Add Improvement Action")

with st.form("action_form"):

    action_sprint = st.text_input("Origin Sprint",placeholder="Sprint 1")

    action_description = st.text_area("Improvement Action",placeholder="Introduce a 24-hour code review turnaround target.")

    owner_role = st.selectbox("Suggested Owner",[
            "Scrum Master",
            "Development Team",
            "QA Team",
            "Product Owner"])

    target_sprint = st.text_input("Target Sprint",placeholder="Sprint 2")

    # success_metric = st.text_input("Success Metric",placeholder="Reduce average review turnaround time.")

    success_metric = st.text_input("Success Metric",placeholder="90% of pull requests receive their first review within 24 working hours.")

    submitted = st.form_submit_button("Save Action")

    # if submitted:
    #
    #     if action_sprint.strip() and action_description.strip():
    #         save_action(action_sprint,action_description,owner_role,target_sprint,success_metric)
    #         st.success("Improvement action saved!")
    #     else:
    #         st.warning("Enter the Origin Sprint and Improvement Action.")

    if submitted:

        if not action_sprint.strip() or not action_description.strip():
            st.warning("Enter the Origin Sprint and Improvement Action.")

        else:

            recommendation_text = f"""
            Recommended Action:
            {action_description}

            Owner:
            {owner_role}

            Success Metric:
            {success_metric}
            """

            validation_result = validate_recommendation(recommendation_text)

            if validation_result["is_valid"]:

                save_action(action_sprint,action_description,owner_role,target_sprint,success_metric)
                st.success("Improvement action saved successfully!")
                st.success("Recommendation quality validation passed.")

            else:

                st.error("Recommendation quality validation failed.")
                failed_checks = [
                    check_name
                    for check_name, passed in validation_result["checks"].items()
                    if not passed]

                for check in failed_checks:
                    st.warning(f"Please correct: {check.replace('_', ' ').title()}")

st.subheader("Existing Improvement Actions")

actions = get_all_actions()

if actions:
    for action in actions:
        action_id = action[0]
        with st.expander(f"Action #{action_id} - {action[2]}"):
            st.write(f"**Origin Sprint:** {action[1]}")
            st.write(f"**Owner:** {action[3]}")
            st.write(f"**Target Sprint:** {action[4]}")
            st.write(f"**Success Metric:** {action[5]}")
            st.write(f"**Current Status:** {action[6]}")

            new_status = st.selectbox("Update Status",["Pending", "In Progress", "Completed"],
                index=["Pending", "In Progress", "Completed"].index(action[6]),key=f"status_{action_id}")

            outcome_notes = st.text_area("Outcome / Follow-up Notes",value=action[7] or "",key=f"outcome_{action_id}")

            if st.button("Update Action",key=f"update_{action_id}"):

                update_action_status(action_id,new_status,outcome_notes)
                st.success("Action updated!")
                st.rerun()

else:
    st.info("No improvement actions have been recorded yet.")



# Evaluate whether retrospective improvement actions are delivering their intended results.

start = time.perf_counter()

st.divider()

st.header("📊 AI Action Effectiveness Analysis")

st.write("Evaluate whether retrospective improvement actions are delivering their intended results.")

if st.button("Evaluate Improvement Effectiveness"):

    with st.spinner("AI Scrum Master is evaluating improvement actions..."):

        try:
            effectiveness_result = analyze_action_effectiveness()
            st.markdown("### Effectiveness Report")
            st.markdown(effectiveness_result)

        except Exception as e:
            st.error(f"Effectiveness analysis failed: {e}")

total = sum(range(10_000_000))
end = time.perf_counter()
print(f"Elapsed time: {end - start:.6f} seconds")
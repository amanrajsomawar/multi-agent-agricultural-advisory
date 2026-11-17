# Multi-Agent Agricultural Advisory System
## Project Report

### 1. Abstract

The Multi-Agent Agricultural Advisory System is an AI-based application designed to generate preliminary agricultural recommendations using soil and weather information.

The system uses multiple specialized agents coordinated through LangGraph. These agents analyze soil properties, evaluate weather conditions, recommend suitable crops using simplified rule-based logic, and generate a combined agricultural advisory.

A Streamlit interface allows users to enter agricultural information, review the results, and approve or reject the generated advisory. The project demonstrates agent collaboration, workflow orchestration, input validation, error handling, and human-in-the-loop decision-making.

### 2. Introduction

Agricultural decisions depend on several factors, including soil nutrient levels, soil pH, temperature, humidity, and rainfall.

Analyzing these factors separately can make the decision-making process difficult. A multi-agent system can divide the overall task into smaller responsibilities and coordinate their outputs.

This project implements a multi-agent agricultural advisory application in which each agent performs a specialized task. LangGraph manages the execution flow, while Streamlit provides an interactive user interface.

### 3. Problem Statement

Farmers and agricultural users need to consider multiple soil and weather parameters when making preliminary crop-selection decisions.

The objective of this project is to develop a system that accepts soil and weather information, processes it through specialized agents, and generates a consolidated agricultural advisory.

The system must also validate user inputs, handle errors, and require human approval before the advisory can be downloaded.

### 4. Project Objectives

- Develop a multi-agent agricultural advisory system.
- Analyze soil nutrient values and pH.
- Evaluate temperature, humidity, and rainfall.
- Generate preliminary crop recommendations.
- Coordinate agents using LangGraph.
- Implement input validation and error handling.
- Provide a Streamlit-based user interface.
- Implement human approval and rejection functionality.
- Test the system using multiple scenarios.

### 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Agent workflow orchestration |
| Streamlit | Interactive web application |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning library included in the environment |
| Python-dotenv | Environment variable management |
| Requests | HTTP request support |

### 6. System Architecture

The application consists of four specialized agents and supporting tools.

**Soil Analysis Agent**

Analyzes:
- Nitrogen
- Phosphorus
- Potassium
- Soil pH

**Weather Analysis Agent**

Analyzes:
- Temperature
- Humidity
- Rainfall

**Crop Recommendation Agent**

Uses soil and weather inputs to generate preliminary crop recommendations for:
- Rice
- Wheat
- Maize
- Cotton
- Groundnut

**Advisory Agent**

Combines the results from the previous agents and prepares a consolidated agricultural advisory. The advisory is marked as requiring human approval.

#### Workflow

```text
User Input
    |
    v
Soil Analysis Agent
    |
    v
Weather Analysis Agent
    |
    v
Crop Recommendation Agent
    |
    v
Advisory Agent
    |
    v
Human Approval
    |
    +------> Approve --> Download Advisory
    |
    +------> Reject
```

If an agent encounters an error, the workflow stops instead of executing the remaining agents.

### 7. Methodology

The project was developed using a modular approach.

**Step 1: Input Collection**

The Streamlit application collects soil and weather parameters from the user.

**Step 2: Soil Analysis**

The Soil Analysis Agent calls the soil analysis tool. The tool validates the nutrient values and pH before generating a preliminary soil assessment.

**Step 3: Weather Analysis**

The Weather Analysis Agent calls the weather analysis tool. Temperature, humidity, and rainfall are validated and evaluated using predefined conditions.

**Step 4: Crop Recommendation**

The Crop Recommendation Agent evaluates the supplied soil and weather parameters using simplified rule-based conditions and generates crop recommendations.

**Step 5: Advisory Generation**

The Advisory Agent combines the available analysis results into a final advisory.

**Step 6: Human Approval**

The generated advisory is presented to the user for review. The user can approve or reject it. Download functionality is available for approved advisories.

### 8. Implementation Details

The application follows a modular folder structure.

- `src/agents/` contains the four specialized agents.
- `src/tools/` contains soil, weather, and crop analysis functions.
- `src/state.py` defines the shared agricultural workflow state.
- `src/workflow.py` defines the LangGraph execution flow.
- `app.py` implements the Streamlit interface.
- `tests/` contains the project test modules.
- `reports/` stores project documentation.

The shared state maintains user inputs, agent analysis results, recommendations, final advisory information, execution logs, errors, and approval status.

#### Input Validation

The tools validate inputs before processing them.

| Parameter | Validation range |
|---|---:|
| Nitrogen | 0–300 |
| Phosphorus | 0–200 |
| Potassium | 0–300 |
| Soil pH | 0–14 |
| Temperature | -10–60 °C |
| Humidity | 0–100% |
| Rainfall | 0–1000 mm |

Invalid values generate errors rather than being processed as valid inputs.

#### Error Handling

Each agent catches execution errors and records them in the shared state. Conditional routing in LangGraph checks for errors after each stage and stops the workflow when an error is present.

#### Human-in-the-Loop Approval

The system includes an approval mechanism in the Streamlit interface.

- Pending: The advisory has been generated and awaits review.
- Approved: The user approves the advisory and can download it.
- Rejected: The user rejects the advisory, and the download is not made available.

### 9. Testing and Evaluation

The project includes four test modules.

| Test module | Test coverage | Result |
|---|---|---|
| `test_scenarios.py` | 10 normal workflow scenarios | 10/10 passed |
| `test_validation.py` | 10 invalid input scenarios | 10/10 passed |
| `test_error_handling.py` | Error propagation and workflow stopping | Passed |
| `test_approval.py` | Pending, approval, and rejection | All passed |

#### Testing Observations

- All 10 normal workflow scenarios completed successfully.
- All 10 input validation tests passed.
- Invalid nitrogen input correctly stopped the workflow.
- The remaining agents did not execute after the Soil Agent error.
- The human approval and rejection checks passed.
- The Streamlit application was manually checked with valid and invalid inputs.

### 10. Results

The project successfully demonstrates a multi-agent workflow for preliminary agricultural advisory generation.

The system can:
- Collect soil and weather information.
- Execute specialized agents in sequence.
- Generate preliminary crop recommendations.
- Combine results into a final advisory.
- Record agent execution logs.
- Stop processing when an error occurs.
- Require human approval before advisory download.

The application also provides an interactive interface for users to review the generated information.

### 11. Challenges Faced

During development, several implementation challenges were addressed:

1. Installing and configuring the required Python dependencies.
2. Organizing the project into modular agents and tools.
3. Managing shared state between agents.
4. Implementing conditional workflow routing.
5. Handling invalid input values and agent errors.
6. Integrating the LangGraph workflow with Streamlit.
7. Implementing human approval and rejection functionality.
8. Testing normal execution and failure scenarios.

### 12. Limitations

- Crop recommendations are based on simplified demonstration rules.
- The system has not been validated against real-world agricultural outcomes.
- The application does not currently integrate live weather information.
- Recommendations depend on the accuracy of the user-provided inputs.
- The application is intended for educational and demonstration purposes, not as a substitute for professional agricultural advice.

### 13. Future Scope

The system can be enhanced through:

- Integration with live weather APIs.
- Use of real agricultural datasets.
- Machine learning-based crop recommendation.
- Integration of regional soil and climate information.
- Use of large language models for detailed explanations.
- Improved recommendation evaluation with agricultural experts.
- Expansion to additional agricultural advisory agents.

### 14. Conclusion

The Multi-Agent Agricultural Advisory System demonstrates how multiple specialized AI agents can collaborate to solve a practical agricultural problem.

Using LangGraph, the project coordinates soil analysis, weather analysis, crop recommendation, and advisory generation. Streamlit provides an interactive interface, while validation, error handling, and human approval improve the reliability of the workflow.

The project successfully demonstrates the core concepts of Agentic AI, including specialized agents, shared state, workflow orchestration, conditional execution, and human-in-the-loop approval.

### 15. References

- LangGraph Documentation: https://docs.langchain.com/oss/python/langgraph/overview
- Streamlit Documentation: https://docs.streamlit.io/
- Python Documentation: https://docs.python.org/3/
- Pandas Documentation: https://pandas.pydata.org/docs/
- NumPy Documentation: https://numpy.org/doc/


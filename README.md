# Multi-Agent Agricultural Advisory System

## Project Overview

The Multi-Agent Agricultural Advisory System is an AI-based application designed to provide preliminary agricultural recommendations using soil and weather information.

The system uses multiple specialized agents coordinated through LangGraph. Each agent performs a specific task, and their outputs are combined to generate an agricultural advisory. A human approval step is included before the advisory can be downloaded.

## Objectives

- Analyze soil nutrient levels and pH.
- Evaluate weather conditions.
- Generate crop recommendations based on provided inputs.
- Coordinate multiple specialized agents using LangGraph.
- Handle invalid inputs and agent execution errors.
- Include a human approval and rejection mechanism.
- Provide an interactive dashboard using Streamlit.

## System Architecture

The application contains four agents:

1. **Soil Analysis Agent:** Analyzes nitrogen, phosphorus, potassium, and soil pH.
2. **Weather Analysis Agent:** Evaluates temperature, humidity, and rainfall.
3. **Crop Recommendation Agent:** Generates crop recommendations using simplified rule-based conditions.
4. **Advisory Agent:** Combines the analysis results into a final agricultural advisory.

LangGraph manages the execution sequence and stops the workflow when an agent encounters an error.

## Technologies Used

- Python
- LangGraph
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Python-dotenv
- Requests

## Project Structure

```text
multi-agent-agricultural-advisory/
│
├── src/
│   ├── agents/
│   │   ├── soil_agent.py
│   │   ├── weather_agent.py
│   │   ├── crop_agent.py
│   │   └── advisory_agent.py
│   │
│   ├── tools/
│   │   ├── soil_tool.py
│   │   ├── weather_tool.py
│   │   └── crop_tool.py
│   │
│   ├── state.py
│   └── workflow.py
│
├── tests/
│   ├── test_scenarios.py
│   ├── test_validation.py
│   ├── test_error_handling.py
│   └── test_approval.py
│
├── results/
├── reports/
├── app.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd multi-agent-agricultural-advisory
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use

1. Enter soil nutrient values: nitrogen, phosphorus, potassium, and pH.
2. Enter weather values: temperature, humidity, and rainfall.
3. Generate the agricultural advisory.
4. Review the soil analysis, weather analysis, and crop recommendations.
5. Approve or reject the generated advisory.
6. Download the advisory if it is approved.

## Testing

The project includes tests for normal scenarios, input validation, error handling, and human approval.

Run the tests using:

```bash
python -m tests.test_scenarios
python -m tests.test_validation
python -m tests.test_error_handling
python -m tests.test_approval
```

### Test Results

- Normal workflow scenarios: 10/10 passed.
- Input validation: 10/10 passed.
- Error propagation: Passed.
- Pending approval: Passed.
- Human approval: Passed.
- Human rejection: Passed.

## Error Handling and Human Approval

The workflow validates input values before processing them. If an agent encounters an error, LangGraph stops the remaining workflow stages.

The final advisory requires human approval before it can be downloaded. Users can approve or reject the generated advisory through the Streamlit interface.

## Limitations

- Crop recommendations use simplified rule-based conditions.
- The recommendations are intended for demonstration and educational purposes, not as validated agronomic advice.
- The system does not currently use live weather data or real-time agricultural databases.
- Recommendation accuracy depends on the supplied input values and implemented rules.

## Future Enhancements

- Integrate live weather APIs.
- Use soil datasets and machine learning models for improved recommendations.
- Add regional crop and climate information.
- Integrate an LLM for more detailed agricultural explanations.
- Improve recommendation evaluation using real agricultural data.

## Conclusion

The Multi-Agent Agricultural Advisory System demonstrates how specialized agents can collaborate through LangGraph to analyze agricultural inputs and generate preliminary recommendations. The project includes workflow orchestration, input validation, error handling, Streamlit integration, and human-in-the-loop approval.


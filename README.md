# FortyGuard Product Evaluation

A hands-on technical evaluation of FortyGuard's temperature intelligence platform, conducted as part of the Data Engineering Internship assessment.

## Project Overview

This project evaluates three FortyGuard products:

- Temperature Intelligence Dashboard
- REST API
- Model Context Protocol (MCP)

The evaluation focuses on API integration, data extraction, transformation, data quality, statistical validation, cross-product consistency, developer experience, and usability.

## Technologies Used

- Python
- Pandas
- Requests
- Python-dotenv
- JSON and GeoJSON
- REST API
- Model Context Protocol (MCP)
- VS Code and Codex
- Git and GitHub

## Project Structure

| File | Description |
|---|---|
| api_test.py | Generates a heatmap through the REST API |
| get_heatmap.py | Polls activity status and retrieves heatmap results |
| data_analysis.py | Extracts, transforms, validates, and analyzes temperature data |
| error_test.py | Tests API authentication and invalid activity handling |
| observations.md | Detailed product observations and improvement suggestions |
| requirements.txt | Python dependencies |
| .env.example | Environment variable configuration template |
| evidence/ | Supporting evaluation evidence |

## Data Engineering Workflow

1. Authenticate with the FortyGuard REST API.
2. Submit a GeoJSON polygon for heatmap generation.
3. Retrieve the generated activity ID.
4. Poll the activity until completion.
5. Store the structured JSON response locally.
6. Extract temperature properties from nested GeoJSON features.
7. Transform the extracted records into a Pandas DataFrame.
8. Validate data quality and calculate descriptive statistics.
9. Export the processed dataset to CSV.
10. Retrieve the same activity through MCP and compare statistics.

## REST API Evaluation

### Request Configuration

| Parameter | Value |
|---|---|
| Location | Phoenix, Arizona, USA |
| Date | September 20, 2025 |
| Time | 14:00 |
| Granularity | 100 meters |
| Area of interest | GeoJSON polygon |

### Data Quality Results

| Metric | Result |
|---|---:|
| Total records | 204 |
| Total columns | 4 |
| Missing values | 0 |
| Duplicate records | 0 |
| Duplicate tile IDs | 0 |

### Temperature Analysis

| Metric | Result |
|---|---:|
| Minimum temperature | 38.6964°C |
| Maximum temperature | 38.8199°C |
| Mean temperature | 38.746291°C |
| Standard deviation | 0.036292°C |
| Median temperature | 38.74105°C |
| Temperature range | 0.1235°C |

The independently calculated Pandas statistics matched the statistics provided by the API.

### API Error Handling

| Test | HTTP status |
|---|---|
| Invalid API key | 401 Unauthorized |
| Invalid activity ID | 404 Not Found |

Both requests returned meaningful error responses.

The initial heatmap submission returned HTTP 200 with a response time of approximately 2.53 seconds. This represents submission latency rather than total heatmap generation time.

## MCP Evaluation

The FortyGuard MCP server was configured using VS Code and Codex with Streamable HTTP transport and bearer-token authentication.

### Results

- Successfully discovered 11 MCP tools.
- Retrieved 24 hourly environmental records.
- Received explicit timezone and timestamp metadata.
- Observed execution latency of 4.199 seconds for the environmental request.
- Consumed 2,900 existing Premium credits for environmental data retrieval.
- Retrieved an existing heatmap using zero additional credits.
- Verified temperature statistics against the REST API.

### Cross-Product Validation

| Metric | REST API | MCP |
|---|---:|---:|
| Minimum | 38.6964°C | 38.6964°C |
| Maximum | 38.8199°C | 38.8199°C |
| Mean | 38.746291°C | 38.746291°C |
| Standard deviation | 0.036292°C | 0.036292°C |

All four statistics matched for the same persisted heatmap activity. The MCP response did not provide the total tile count, so record-count consistency could not be verified through MCP.

## Dashboard Evaluation

The Arizona demonstration heatmap was used to explore:

- Interactive temperature visualization
- Location-specific temperature information
- Continuous and classed color modes
- Configurable color schemes and temperature legends
- Heatmap statistics and distribution charts
- Environmental parameter interfaces
- Time-of-measure configuration
- Recurring monitoring configuration
- Satellite and street-view segmentation options
- Heat intelligence report interface
- Temporal map comparison interface

## Key Findings

- Structured API responses support Python-based ETL workflows.
- REST API and MCP provide consistent statistics for the same persisted activity.
- MCP trace IDs, activity IDs, execution latency, and credit metadata support observability.
- The Dashboard provides useful spatial visualization and built-in statistical analysis.
- Improvements in response-schema consistency, documentation, and onboarding could further enhance the developer experience.

Detailed recommendations are available in observations.md.

## Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local .env file using .env.example and provide a valid FortyGuard API key.

## Execution

Generate a heatmap:

```bash
python api_test.py
```

Copy the returned activity ID and retrieve the results:

```bash
python get_heatmap.py
```

Analyze the retrieved dataset:

```bash
python data_analysis.py
```

Test API error handling:

```bash
python error_test.py
```

Heatmap generation may consume account credits. Review applicable pricing and permissions before execution.

## Security and Data Privacy

API credentials, virtual environments, raw API responses, and generated CSV datasets are excluded from version control.

## Evaluation Limitations

This evaluation verifies internal data quality and consistency between product interfaces. It does not independently establish real-world temperature accuracy.

Advanced Dashboard interfaces were explored, but segmentation generation, recurring monitoring, heat intelligence report generation, and map comparison generation were not executed.

## Author

Vinyas

Data Engineering Internship Product Evaluation
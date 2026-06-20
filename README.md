# Gemini Manim Generator

A Python-based tool that uses Google's Gemini API to generate educational Manim animations directly from natural language prompts.

This project was developed as part of the **Animatrix Program**.

---

# Phase 1: LLM Integration and Manim Code Generation

## Objective

The goal of this phase was to integrate a Large Language Model (Google Gemini) with the Manim animation framework and evaluate the quality of AI-generated educational animations.

The system converts a user prompt into executable Manim code, allowing rapid creation of educational visualizations.

---

## Workflow

```text
User Prompt
      ↓
 Gemini API
      ↓
 Generated Manim Code
      ↓
 Code Review & Analysis
      ↓
 Video Rendering
```

---

## Project Structure

```text
gemini-manim-generator/
│
├── generate_scene.py
├── pythagoras.py
├── fourier_series.py
├── ANALYSIS.md
├── README.md
└── media/
```

---

## Components

### generate_scene.py

Main application responsible for:

* Loading API credentials from environment variables
* Sending prompts to Gemini
* Receiving generated Manim code
* Extracting Python code from model responses
* Saving generated scenes automatically

---

### pythagoras.py

AI-generated Manim scene demonstrating the Pythagorean Theorem.

Key Concepts:

* Right triangles
* Geometric proof
* Area relationships

Rendered Successfully: ✅

---

### fourier_series.py

AI-generated Manim scene demonstrating Fourier Series approximation of a square wave.

Key Concepts:

* Harmonic decomposition
* Fourier Series
* Function approximation

Rendered Successfully: ✅

---

## Technologies Used

* Python 3.13
* Google Gemini API
* Manim Community Edition
* python-dotenv
* Git & GitHub

---

## Results

The system successfully generated executable Manim animations from natural language prompts.

Generated animations were reviewed and rendered successfully using Manim Community Edition.

Examples completed:

1. Pythagorean Theorem Visualization
2. Fourier Series Approximation of a Square Wave

---

## Critical Evaluation

A detailed analysis of generated outputs is provided in:

```text
ANALYSIS.md
```

The analysis focuses on:

* Visual clarity
* Educational effectiveness
* Readability
* Code quality
* Limitations of AI-generated content

---

## Key Learnings

Through this phase, the following concepts were explored:

* LLM API Integration
* Prompt Engineering
* Automated Code Generation
* Manim Animation Development
* AI Output Validation
* Git-Based Project Management

---

## Future Work

Future phases may include:

* Multi-scene animation generation
* Automatic rendering pipelines
* Scene validation and correction
* Educational content generation workflows
* Improved prompt engineering strategies

---

## Author

Priyanshu Yadav

B.Tech, Materials Science and Engineering

Indian Institute of Technology Kanpur (IIT Kanpur)

---

## Animatrix Progress

### Phase 1: LLM Integration and Manim Code Generation ✅

* Gemini API integrated
* Natural language prompts converted to Manim code
* Multiple scenes generated
* Animations rendered successfully
* Critical analysis completed

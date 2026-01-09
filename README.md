# The Referee ⚖️

An objective comparison tool that helps you choose between options by showing data, not opinions.

## Features

- **Objective Analysis**: Never says "X is better" - instead shows "X is better for [Scenario A], while Y is better for [Scenario B]"
- **Side-by-Side Tables**: Clean markdown tables comparing options across multiple aspects
- **Explicit Trade-offs**: Always lists what you lose by picking one option over another
- **Context-Specific Recommendations**: Shows when each option is better for specific scenarios
- **Professional UI**: Clean, modern interface with gradient styling

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
streamlit run app.py
```

3. Open your browser to `http://localhost:8501`

## Usage

1. Enter any comparison query (e.g., "Node.js vs Python", "React vs Vue")
2. Click "Analyze" or use the quick example buttons
3. Review the side-by-side comparison table
4. Check the trade-offs section to understand what you lose with each choice
5. Use the scenario-specific recommendations to make your decision

## Built-in Comparisons

The app includes detailed comparisons for:
- **Node.js vs Python**: Performance, ecosystem, learning curve, etc.
- **React vs Vue**: Community, bundle size, development tools, etc.
- **MySQL vs PostgreSQL**: ACID compliance, data types, performance, etc.
- **Generic comparisons**: For any "X vs Y" query

## The Referee Philosophy

1. **Rule 1**: Never say "X is better." Always provide context.
2. **Rule 2**: Always generate comparison tables.
3. **Rule 3**: Always explicitly list trade-offs.

This ensures objective, data-driven decisions rather than subjective opinions.
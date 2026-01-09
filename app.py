import streamlit as st
import pandas as pd
import time

def mock_llm_comparison(query):
    """
    Mock LLM function that generates comparison data based on the query.
    In a real implementation, this would call an actual LLM API.
    """
    # Simulate API call delay
    time.sleep(1)
    
    # Parse the query to extract options
    query_lower = query.lower()
    
    # Common comparison patterns
    if "node" in query_lower and "python" in query_lower:
        return generate_nodejs_python_comparison()
    elif "react" in query_lower and "vue" in query_lower:
        return generate_react_vue_comparison()
    elif "mysql" in query_lower and "postgresql" in query_lower:
        return generate_mysql_postgresql_comparison()
    else:
        # Generic comparison for any "X vs Y" query
        parts = query.replace(" vs ", " vs. ").split(" vs. ")
        if len(parts) == 2:
            return generate_generic_comparison(parts[0].strip(), parts[1].strip())
        else:
            return generate_default_comparison(query)

def generate_nodejs_python_comparison():
    data = {
        "Aspect": [
            "Performance",
            "Learning Curve", 
            "Ecosystem",
            "Concurrency",
            "Development Speed",
            "Enterprise Support",
            "Memory Usage",
            "Deployment"
        ],
        "Node.js": [
            "Excellent for I/O operations",
            "Moderate (JavaScript knowledge required)",
            "Massive npm ecosystem",
            "Event-driven, single-threaded",
            "Fast prototyping",
            "Good corporate backing",
            "Lower memory footprint",
            "Simple containerization"
        ],
        "Python": [
            "Good for CPU-intensive tasks",
            "Beginner-friendly syntax",
            "Rich scientific/ML libraries",
            "Multi-threading support",
            "Rapid development",
            "Excellent enterprise adoption",
            "Higher memory usage",
            "Multiple deployment options"
        ]
    }
    
    trade_offs = [
        "**Choosing Node.js:** You gain speed for real-time apps but lose Python's data science ecosystem",
        "**Choosing Python:** You gain ML/AI capabilities but lose Node.js's event-driven performance for web apps",
        "**Choosing Node.js:** You get faster JSON processing but lose Python's readability for complex logic",
        "**Choosing Python:** You get better debugging tools but lose Node.js's unified JavaScript stack"
    ]
    
    scenarios = {
        "Node.js is better for": [
            "Real-time applications (chat, gaming)",
            "REST APIs with high I/O",
            "Single-page applications",
            "Microservices architecture"
        ],
        "Python is better for": [
            "Data analysis and machine learning",
            "Scientific computing",
            "Backend systems with complex logic",
            "Automation and scripting"
        ]
    }
    
    return data, trade_offs, scenarios

def generate_react_vue_comparison():
    data = {
        "Aspect": [
            "Learning Curve",
            "Performance",
            "Community Size",
            "Bundle Size",
            "Development Tools",
            "Job Market",
            "Flexibility",
            "Documentation"
        ],
        "React": [
            "Steeper (JSX, concepts)",
            "Excellent with optimizations",
            "Largest community",
            "Larger base bundle",
            "Extensive DevTools",
            "More job opportunities",
            "Highly flexible",
            "Good, community-driven"
        ],
        "Vue": [
            "Gentler learning curve",
            "Great out-of-the-box",
            "Growing community",
            "Smaller bundle size",
            "Great built-in tools",
            "Growing job market",
            "Opinionated structure",
            "Excellent official docs"
        ]
    }
    
    trade_offs = [
        "**Choosing React:** You gain flexibility and job opportunities but lose Vue's simplicity",
        "**Choosing Vue:** You gain easier learning and better docs but lose React's ecosystem size",
        "**Choosing React:** You get more third-party libraries but lose Vue's built-in solutions",
        "**Choosing Vue:** You get faster initial development but lose React's market dominance"
    ]
    
    scenarios = {
        "React is better for": [
            "Large-scale applications",
            "Teams with JavaScript expertise",
            "Projects needing extensive third-party libraries",
            "Career growth opportunities"
        ],
        "Vue is better for": [
            "Rapid prototyping",
            "Teams new to frameworks",
            "Projects with tight deadlines",
            "Applications needing quick setup"
        ]
    }
    
    return data, trade_offs, scenarios

def generate_mysql_postgresql_comparison():
    data = {
        "Aspect": [
            "Performance",
            "ACID Compliance",
            "Data Types",
            "Replication",
            "Licensing",
            "Learning Curve",
            "Enterprise Features",
            "Community"
        ],
        "MySQL": [
            "Fast for read-heavy workloads",
            "InnoDB engine compliant",
            "Standard SQL types",
            "Master-slave replication",
            "Dual license (GPL/Commercial)",
            "Easier to start",
            "Good (Oracle backing)",
            "Large, established"
        ],
        "PostgreSQL": [
            "Better for complex queries",
            "Fully ACID compliant",
            "Rich data types (JSON, arrays)",
            "Streaming replication",
            "Open source (PostgreSQL License)",
            "Steeper learning curve",
            "Advanced features built-in",
            "Growing rapidly"
        ]
    }
    
    trade_offs = [
        "**Choosing MySQL:** You gain simplicity and speed but lose PostgreSQL's advanced features",
        "**Choosing PostgreSQL:** You gain data integrity and features but lose MySQL's simplicity",
        "**Choosing MySQL:** You get easier hosting options but lose PostgreSQL's extensibility",
        "**Choosing PostgreSQL:** You get better standards compliance but lose MySQL's widespread adoption"
    ]
    
    scenarios = {
        "MySQL is better for": [
            "Web applications with simple queries",
            "Read-heavy workloads",
            "Teams new to databases",
            "Projects needing quick setup"
        ],
        "PostgreSQL is better for": [
            "Complex analytical queries",
            "Applications requiring data integrity",
            "Projects using advanced data types",
            "Enterprise applications"
        ]
    }
    
    return data, trade_offs, scenarios

def generate_generic_comparison(option1, option2):
    data = {
        "Aspect": [
            "Popularity",
            "Learning Curve",
            "Performance",
            "Community Support",
            "Documentation",
            "Use Cases"
        ],
        option1.title(): [
            "Established in market",
            "Moderate learning curve",
            "Good performance",
            "Active community",
            "Well documented",
            "General purpose"
        ],
        option2.title(): [
            "Growing popularity",
            "Varies by complexity",
            "Competitive performance",
            "Supportive community",
            "Good documentation",
            "Specialized use cases"
        ]
    }
    
    trade_offs = [
        f"**Choosing {option1.title()}:** You gain market stability but may lose cutting-edge features",
        f"**Choosing {option2.title()}:** You gain innovation but may lose proven stability",
        f"**Choosing {option1.title()}:** You get established patterns but lose flexibility",
        f"**Choosing {option2.title()}:** You get modern approaches but lose widespread adoption"
    ]
    
    scenarios = {
        f"{option1.title()} is better for": [
            "Established projects",
            "Risk-averse environments",
            "Large teams",
            "Long-term maintenance"
        ],
        f"{option2.title()} is better for": [
            "New projects",
            "Innovation-focused teams",
            "Specific use cases",
            "Rapid development"
        ]
    }
    
    return data, trade_offs, scenarios

def generate_default_comparison(query):
    data = {
        "Aspect": [
            "Complexity",
            "Learning Resources",
            "Community",
            "Performance",
            "Maintenance"
        ],
        "Option A": [
            "Moderate complexity",
            "Good learning resources",
            "Active community",
            "Solid performance",
            "Regular updates"
        ],
        "Option B": [
            "Different complexity level",
            "Available resources",
            "Supportive community",
            "Competitive performance",
            "Maintained actively"
        ]
    }
    
    trade_offs = [
        "**Choosing Option A:** You gain certain benefits but lose others",
        "**Choosing Option B:** You gain different advantages but trade off other features",
        "**General Trade-off:** Every choice involves compromises based on your specific needs"
    ]
    
    scenarios = {
        "Option A is better for": [
            "Specific scenario A",
            "Particular use case A",
            "Certain team structures"
        ],
        "Option B is better for": [
            "Different scenario B",
            "Alternative use case B",
            "Other team needs"
        ]
    }
    
    return data, trade_offs, scenarios

def main():
    st.set_page_config(
        page_title="The Referee",
        page_icon="⚖️",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Custom CSS for professional styling
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 0 0 10px 10px;
    }
    .comparison-table {
        margin: 2rem 0;
    }
    .trade-offs-section {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 2rem 0;
    }
    .scenarios-section {
        background-color: #fff3cd;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #ffc107;
        margin: 2rem 0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 5px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>⚖️ The Referee</h1>
        <p>Objective comparisons with data, not opinions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input section
    st.markdown("### What would you like to compare?")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        user_query = st.text_input(
            "",
            placeholder="e.g., 'Node.js vs Python', 'React vs Vue', 'MySQL vs PostgreSQL'",
            help="Enter any comparison query and I'll provide an objective analysis"
        )
    
    with col2:
        analyze_button = st.button("🔍 Analyze", type="primary")
    
    # Quick examples
    st.markdown("**Quick Examples:**")
    example_cols = st.columns(3)
    
    with example_cols[0]:
        if st.button("Node.js vs Python"):
            user_query = "Node.js vs Python"
            analyze_button = True
    
    with example_cols[1]:
        if st.button("React vs Vue"):
            user_query = "React vs Vue"
            analyze_button = True
    
    with example_cols[2]:
        if st.button("MySQL vs PostgreSQL"):
            user_query = "MySQL vs PostgreSQL"
            analyze_button = True
    
    # Analysis section
    if analyze_button and user_query:
        with st.spinner("🤔 Analyzing your comparison..."):
            comparison_data, trade_offs, scenarios = mock_llm_comparison(user_query)
        
        st.markdown("---")
        
        # Comparison table
        st.markdown("### 📊 Side-by-Side Comparison")
        df = pd.DataFrame(comparison_data)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
        
        # Trade-offs section
        st.markdown("""
        <div class="trade-offs-section">
            <h3>⚖️ Trade-offs</h3>
            <p><em>What you lose by picking one over the other:</em></p>
        </div>
        """, unsafe_allow_html=True)
        
        for trade_off in trade_offs:
            st.markdown(f"• {trade_off}")
        
        # Scenarios section
        st.markdown("""
        <div class="scenarios-section">
            <h3>🎯 When to Choose What</h3>
            <p><em>Context-specific recommendations:</em></p>
        </div>
        """, unsafe_allow_html=True)
        
        scenario_cols = st.columns(2)
        
        for i, (scenario_title, scenario_list) in enumerate(scenarios.items()):
            with scenario_cols[i % 2]:
                st.markdown(f"**{scenario_title}:**")
                for scenario in scenario_list:
                    st.markdown(f"• {scenario}")
                st.markdown("")
    
    elif analyze_button and not user_query:
        st.warning("⚠️ Please enter a comparison query first!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem 0;">
        <p>🏛️ <strong>The Referee</strong> - Objective comparisons based on data, not opinions</p>
        <p><em>Remember: There's no universal "better" - only better for your specific context</em></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
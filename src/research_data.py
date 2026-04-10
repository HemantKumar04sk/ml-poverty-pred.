# Research insights for different census categories

RESEARCH_INSIGHTS = {
    'age': "Life-cycle poverty theory suggests that poverty risk is highest in childhood and old age, and lowest during the middle working years.",
    'workclass': {
        'Private': "The private sector accounts for the largest share of employment, yet wage inequality remains high compared to public sector jobs.",
        'Self-emp-inc': "Self-employed individuals with incorporated businesses often fall into higher income brackets due to asset ownership.",
        'Local-gov': "Public sector employment generally offers more stable income and better benefits, reducing the risk of sudden poverty."
    },
    'education': {
        'Bachelors': "Research by the Bureau of Labor Statistics shows that Bachelor's degree holders earn about 67% more than those with only a high school diploma.",
        'Masters': "A Master's degree provides a significant 'wage premium', especially in STEM and managerial fields.",
        'HS-grad': "High school graduates are nearly 3 times more likely to live in poverty compared to those with a college degree.",
        'Doctorate': "Doctorate holders have the lowest unemployment rates and some of the highest lifetime earnings across all education levels."
    },
    'occupation': {
        'Exec-managerial': "Managerial roles are high-skill, high-wage occupations that strongly correlate with incomes above $50K.",
        'Prof-specialty': "Professional specialty roles (doctors, lawyers, engineers) require specialized training which commands a premium in the labor market.",
        'Craft-repair': "Skilled craft and repair jobs provide a middle-income path that often exceeds the $50K threshold with experience.",
        'Other-service': "Service sector jobs often suffer from lower hourly wages and less job stability, contributing to higher poverty risk."
    },
    'marital-status': {
        'Married-civ-spouse': "Dual-income households are one of the strongest predictors for staying above the poverty line.",
        'Never-married': "Single-person households often face higher relative costs of living, which can increase the risk of financial strain."
    }
}

def get_research_insight(category, value=None):
    """
    Returns a research-based fact for a given category and optional value.
    """
    insight = RESEARCH_INSIGHTS.get(category)
    if isinstance(insight, dict) and value:
        return insight.get(value, f"Research shows that {category} plays a vital role in determining long-term socioeconomic status.")
    return insight if isinstance(insight, str) else "Understanding this factor helps in mapping real-world economic risks."

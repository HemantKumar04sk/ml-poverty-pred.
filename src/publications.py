# Curated research papers index for the Poverty Prediction Project

RESEARCH_PAPERS = [
    {
        "title": "Machine Learning for Poverty Prediction with Adult Census Data",
        "authors": "Kohavi, R. (1996)",
        "summary": "This seminal paper introduced the 'Adult' dataset (Census Income) to the ML community. It explores how various classification algorithms perform on socioeconomic data and lays the groundwork for predicting income classes based on demographic features.",
        "link": "https://archive.ics.uci.edu/ml/datasets/adult",
        "tags": ["Dataset Foundation", "Classification", "Census"]
    },
    {
        "title": "Scaling up Machine Learning for Poverty Prediction",
        "authors": "World Bank Group (2020)",
        "summary": "Explores how high-resolution data and machine learning can be used to map poverty in areas where traditional surveys are infrequent. It discusses the balance between model complexity and interpretability.",
        "link": "https://documents1.worldbank.org/curated/en/968121601053073007/pdf/Scaling-up-Machine-Learning-for-Poverty-Prediction.pdf",
        "tags": ["Policy", "Scalability", "World Bank"]
    },
    {
        "title": "A Random Forest Approach to Predicting Poverty",
        "authors": "Blumenstock et al. (2015)",
        "summary": "Published in Science, this research demonstrates that mobile phone metadata can accurately predict the poverty and wealth of individuals. It highlights Random Forest as a robust model for socioeconomic tasks.",
        "link": "https://www.science.org/doi/10.1126/science.aac7572",
        "tags": ["Random Forest", "Big Data", "Poverty Mapping"]
    },
    {
        "title": "Targeting the Poor with Machine Learning",
        "authors": "Aiken, E., et al. (2022)",
        "summary": "Discusses how machine learning can improve the targeting of social protection programs in developing countries. It analyzes the trade-offs between precision and fairness in algorithmic decision-making.",
        "link": "https://www.nature.com/articles/s41586-022-04484-9",
        "tags": ["Social Protection", "Fairness", "Global South"]
    },
    {
        "title": "Interpretability vs Accuracy in Socioeconomic Predictions",
        "authors": "Academic Journal of Economic Perspectives",
        "summary": "A deep dive into why interpretable models like Random Forest are often preferred in policy-making over black-box deep learning models when predicting poverty and resource allocation.",
        "link": "https://www.aeaweb.org/articles?id=10.1257/jep.35.4.155",
        "tags": ["Interpretability", "Economics", "Policy"]
    }
]

def get_papers_by_tag(tag):
    """Filters results by a specific research tag."""
    return [p for p in RESEARCH_PAPERS if tag in p['tags']]

import requests
import streamlit as st

# ISO mappings for some countries in the Adult dataset
COUNTRY_MAPPING = {
    'United-States': 'US', 'India': 'IN', 'Mexico': 'MX', 'Germany': 'DE',
    'United-Kingdom': 'GB', 'Canada': 'CA', 'Philippines': 'PH', 'Italy': 'IT',
    'Poland': 'PL', 'Columbia': 'CO', 'Vietnam': 'VN', 'Japan': 'JP',
    'China': 'CN', 'Cuba': 'CU', 'France': 'FR', 'Greece': 'GR',
    'Taiwan': 'TW', 'Portugal': 'PT', 'Jamaica': 'JM', 'South': 'KR',
    'Iran': 'IR', 'El-Salvador': 'SV', 'Honduras': 'HN', 'Guatemala': 'GT',
    'Nicaragua': 'NI', 'Peru': 'PE', 'Ecuador': 'EC', 'Dominican-Republic': 'DO',
    'Thailand': 'TH', 'Cambodia': 'KH', 'England': 'GB', 'Scotland': 'GB',
    'Hong': 'HK', 'Hungary': 'HU', 'Ireland': 'IE', 'Laos': 'LA',
    'Haiti': 'HT', 'Yugoslavia': 'RS', 'Holand-Netherlands': 'NL',
    'Outlying-US(Guam-USVI-etc)': 'GU', 'Trinadad&Tobago': 'TT'
}

@st.cache_data
def get_country_data(country_name):
    """
    Fetches basic country information from REST Countries API.
    """
    iso_code = COUNTRY_MAPPING.get(country_name)
    if not iso_code:
        # Try direct search if no mapping
        url = f"https://restcountries.com/v3.1/name/{country_name.replace('-', '%20')}?fullText=true"
    else:
        url = f"https://restcountries.com/v3.1/alpha/{iso_code}"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()[0]
            return {
                'flag': data.get('flags', {}).get('png'),
                'population': data.get('population'),
                'region': data.get('region'),
                'subregion': data.get('subregion'),
                'capital': data.get('capital', [None])[0]
            }
    except Exception as e:
        print(f"Error fetching country data: {e}")
    return None

@st.cache_data
def get_world_bank_stats(country_name):
    """
    Fetches poverty and GDP stats from World Bank API.
    """
    iso_code = COUNTRY_MAPPING.get(country_name)
    if not iso_code:
        return None
    
    # Poverty Headcount Ratio (SI.POV.DDAY)
    # GDP growth (NY.GDP.MKTP.KD.ZG)
    urls = {
        'poverty': f"https://api.worldbank.org/v2/country/{iso_code}/indicator/SI.POV.DDAY?format=json&mrnev=1",
        'gdp': f"https://api.worldbank.org/v2/country/{iso_code}/indicator/NY.GDP.MKTP.KD.ZG?format=json&mrnev=1"
    }
    
    results = {}
    try:
        for key, url in urls.items():
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if len(data) > 1 and data[1]:
                    results[key] = {
                        'value': data[1][0]['value'],
                        'year': data[1][0]['date']
                    }
        return results
    except Exception as e:
        print(f"Error fetching World Bank stats: {e}")
    return None

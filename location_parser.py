
import pandas as pd


# US states and abbreviations
US_STATES = {
    "Alaska": "Alaska",
    "Nevada": "Nevada",
    "Hawaii": "Hawaii",
    "New Mexico": "New Mexico",
    "Texas": "Texas",
    "Wyoming": "Wyoming",
    "Oregon": "Oregon",
    "Utah": "Utah",
    "Colorado": "Colorado",
    "California": "California",
    "Idaho": "Idaho",
    "Washington": "Washington",
    "Montana": "Montana",
    "Oklahoma": "Oklahoma",
    "Kansas": "Kansas",
    "Louisiana": "Louisiana",
    "Minnesota": "Minnesota",
    "Missouri": "Missouri",
    "Tennessee": "Tennessee",
    "Arizona": "Arizona",
    "Florida": "Florida",
    "Illinois": "Illinois",
    "Nebraska": "Nebraska",
    "New Hampshire": "New Hampshire",
    "Mississippi": "Mississippi",
    "North Dakota": "North Dakota",
    "Michigan": "Michigan",
    "Alabama": "Alabama",
    "New York": "New York",
    "CA": "California",
    "NV": "Nevada"
}


# US territories
US_TERRITORIES = {
    "Puerto Rico",
    "Guam",
    "U.S. Virgin Islands",
    "Northern Mariana Islands"
}


# Recognized countries in the dataset
COUNTRIES = {
    "Indonesia",
    "Philippines",
    "Japan",
    "Vanuatu",
    "Russia",
    "Papua New Guinea",
    "Mexico",
    "Chile",
    "China",
    "Tonga",
    "Panama",
    "Greece",
    "New Zealand",
    "Dominican Republic",
    "New Caledonia",
    "Argentina",
    "Peru",
    "Solomon Islands",
    "Fiji",
    "Timor Leste",
    "Colombia",
    "Iran",
    "Afghanistan",
    "India",
    "Guatemala",
    "Canada",
    "Tajikistan",
    "Taiwan",
    "El Salvador",
    "Burma (Myanmar)",
    "Venezuela",
    "Pakistan",
    "Nicaragua",
    "Turkey",
    "Italy",
    "Costa Rica",
    "Wallis and Futuna",
    "Bolivia",
    "Australia",
    "Tanzania",
    "Iceland",
    "Micronesia",
    "Kyrgyzstan",
    "Portugal",
    "Yemen",
    "Ethiopia",
    "Svalbard and Jan Mayen",
    "Somalia",
    "Nepal",
    "Mauritius",
    "Azerbaijan",
    "Spain",
    "Guadeloupe",
    "Saint Helena",
    "Samoa",
    "MX",
    "Anguilla",
    "Ecuador",
    "Kazakhstan",
    "Poland",
    "Vietnam",
    "Romania",
    "Albania",
    "Iraq",
    "Cuba",
    "Oman",
    "Mongolia",
    "Federated States of Micronesia",
    "Ukraine",
    "Saint Eustatius and Saba",
    "Honduras",
    "Cayman Islands",
    "Morocco",
    "Austria",
    "Bhutan",
    "Norway",
    "Uzbekistan",
    "Laos",
    "Palau",
    "Namibia",
    "Libya",
    "Martinique",
    "Lebanon",
    "Georgia",
    "Algeria",
    "Uganda",
    "Jamaica",
    "Turkmenistan",
    "Democratic Republic of the Congo",
    "Israel",
    "Eritrea",
    "Mayotte",
    "Saint Kitts and Nevis",
    "South Africa",
    "Malaysia",
    "Haiti",
    "Syria",
    "Egypt",
    "Saint Lucia",
    "Sudan",
    "Djibouti",
    "Trinidad and Tobago",
    "Angola",
    "Saint Pierre and Miquelon",
    "Bangladesh",
    "Gabon",
    "Thailand",
    "Guinea",
    "Barbados",
    "Bosnia and Herzegovina",
    "Croatia",
    "Denmark",
    "Antigua and Barbuda",
    "Kuwait",
    "Serbia",
    "Mozambique",
    "Brazil",
    "Switzerland",
    "United Kingdom",
    "Burundi"
}


# Geographic regions associated with a country
REGION_COUNTRY_MAP = {
    "Japan region": "Japan",
    "India region": "India",
    "Russia region": "Russia",
    "New Zealand region": "New Zealand",
    "Fiji region": "Fiji",
    "Vanuatu region": "Vanuatu",
    "Iceland region": "Iceland",
    "French Polynesia region": "French Polynesia",
    "Western Australia": "Australia",
    "off the coast of Oregon": "United States",
    "off the coast of Washington": "United States",
    "off the coast of Southeastern Alaska": "United States",
    "south of Alaska": "United States",
    "Gulf of Alaska": "United States",
    "off the coast of Ecuador": "Ecuador",
    "off the west coast of northern Sumatra": "Indonesia"
}


def parse_location(place):
    """
    Extract country and region information from a USGS place description.
    """

    if pd.isna(place) or not str(place).strip():
        return None, None

    place = str(place).strip()

    # Get the final location component
    location = place.rsplit(",", 1)[-1].strip()

    # Check US states
    if location in US_STATES:
        return "United States", US_STATES[location]

    # Check US territories
    if location in US_TERRITORIES:
        return "United States", location

    # Check recognized countries
    if location in COUNTRIES:
        country = location

        if country == "MX":
            country = "Mexico"
        if country == "Turkey":
            country = "Türkiye"
        elif country == "Timor Leste":
            country = "Timor-Leste"
        elif country == "Burma (Myanmar)":
            country = "Myanmar"

        return country, None

    # Check known geographic regions
    if location in REGION_COUNTRY_MAP:
        return REGION_COUNTRY_MAP[location], location

    # Handle country-related region descriptions
    if location.endswith(" region"):
        base_name = location[:-7].strip()

        if base_name in COUNTRIES:
            if base_name == "Turkey":
                base_name = "Türkiye"
            elif base_name == "Timor Leste":
                base_name = "Timor-Leste"

            return base_name, location

    # Unknown locations are kept as regions
    return None, location


def add_location_columns(df):
    """
    Add country and region columns to the earthquake DataFrame.
    """

    result = df.copy()

    location_data = result["place"].apply(parse_location)

    result["country"] = location_data.apply(lambda x: x[0])
    result["region"] = location_data.apply(lambda x: x[1])

    return result

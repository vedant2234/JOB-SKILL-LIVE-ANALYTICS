"""
Comprehensive filter options for Skill Explorer: cities, job types, job levels, countries (worldwide).
"""

# Major cities across all continents (200+)
FILTER_CITIES = [
    "(Any city)",
    "Abidjan", "Abu Dhabi", "Accra", "Addis Ababa", "Ahmedabad", "Albuquerque", "Alexandria",
    "Almaty", "Amman", "Amsterdam", "Anchorage", "Ankara", "Antwerp", "Asunción", "Athens",
    "Atlanta", "Auckland", "Austin", "Baghdad", "Baku", "Baltimore", "Bangalore", "Bangkok",
    "Barcelona", "Beijing", "Beirut", "Belfast", "Belgrade", "Berlin", "Birmingham",
    "Bogotá", "Boston", "Brasília", "Bratislava", "Brisbane", "Brussels", "Bucharest", "Budapest",
    "Buenos Aires", "Cairo", "Calgary", "Cape Town", "Caracas", "Casablanca", "Charlotte",
    "Chennai", "Chicago", "Chittagong", "Cincinnati", "Cleveland", "Cologne", "Colombo",
    "Columbus", "Copenhagen", "Dallas", "Dar es Salaam", "Delhi", "Denver", "Detroit",
    "Dhaka", "Doha", "Dubai", "Dublin", "Düsseldorf", "Edinburgh",
    "Edmonton", "Frankfurt", "Geneva", "Genoa", "Glasgow", "Gothenburg", "Guangzhou",
    "Guatemala City", "Hamburg", "Hanoi", "Havana", "Helsinki", "Ho Chi Minh City", "Hong Kong",
    "Houston", "Hyderabad", "Indianapolis", "İzmir", "Jakarta", "Jerusalem", "Johannesburg",
    "Kabul", "Karachi", "Kathmandu", "Khartoum", "Kiev", "Kingston", "Kolkata", "Kuala Lumpur",
    "Kuwait City", "Lagos", "Lahore", "Las Vegas", "Lima", "Lisbon", "London", "Los Angeles",
    "Luanda", "Luxembourg", "Lyon", "Madrid", "Managua", "Manila", "Melbourne", "Mexico City",
    "Miami", "Milan", "Minsk", "Montevideo", "Montreal", "Moscow", "Mumbai", "Munich",
    "Nairobi", "Naples", "Nashville", "New Delhi", "New Orleans", "New York", "Nice",
    "Oslo", "Ottawa", "Panama City", "Paris", "Perth", "Philadelphia", "Phoenix", "Portland",
    "Prague", "Pretoria", "Québec City", "Quito", "Raleigh", "Reykjavik", "Riga", "Rio de Janeiro",
    "Riyadh", "Rome", "Rotterdam", "Saint Petersburg", "Salt Lake City", "San Antonio",
    "San Diego", "San Francisco", "San José", "San Juan", "Santiago", "São Paulo", "Seattle",
    "Seoul", "Shanghai", "Singapore", "Sofia", "Stuttgart", "Stockholm", "Sydney", "Taipei",
    "Tallinn", "Tampa", "Tbilisi", "Tehran", "Tel Aviv", "The Hague", "Tianjin", "Tijuana",
    "Tokyo", "Toronto", "Toulouse", "Tunis", "Turin", "Valencia", "Vancouver", "Vienna",
    "Vilnius", "Warsaw", "Washington D.C.", "Wellington", "Winnipeg", "Wrocław", "Zagreb",
    "Zürich", "Bloomington", "Madison", "Austin", "Raleigh-Durham", "Denver", "Minneapolis",
    "Austin", "Nashville", "Columbus", "Charlotte", "San Jose", "Oakland", "Sacramento",
    "Orlando", "Tampa", "Miami", "Atlanta", "Raleigh", "Washington", "Baltimore", "Boston",
    "Philadelphia", "Pittsburgh", "Cleveland", "Detroit", "Chicago", "Minneapolis", "St. Louis",
    "Kansas City", "Denver", "Phoenix", "San Diego", "Los Angeles", "San Francisco", "Seattle",
]

# Job types (work arrangement and employment type)
FILTER_JOB_TYPES = [
    "(Any type)",
    "Full-time", "Part-time", "Contract", "Contract-to-Hire", "Temporary", "Temporary-to-Hire",
    "Internship", "Volunteer", "Freelance", "Consulting", "Gig", "Seasonal",
    "Remote", "Hybrid", "On-site", "Onsite", "Work From Home", "WFH",
]

# Job levels / position seniority
FILTER_JOB_LEVELS = [
    "(Any level)",
    "Intern", "Internship", "Entry-level", "Entry Level", "Junior", "Associate",
    "Mid-Senior", "Mid-level", "Mid Level", "Senior", "Lead", "Staff", "Principal",
    "Manager", "Senior Manager", "Director", "Senior Director",
    "Vice President", "VP", "C-Level", "C-Suite", "Chief", "Executive", "Executive-level",
    "Specialist", "Expert", "Consultant", "Senior Consultant",
]

# Countries and regions (maximum coverage worldwide)
FILTER_COUNTRIES = [
    "(Any country)",
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Argentina", "Armenia",
    "Australia", "Austria", "Azerbaijan", "Bahrain", "Bangladesh", "Belarus", "Belgium",
    "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil",
    "Brunei", "Bulgaria", "Burkina Faso", "Burundi", "Cambodia", "Cameroon", "Canada",
    "Cape Verde", "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros",
    "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic", "Czechia",
    "Denmark", "Djibouti", "Dominican Republic", "Ecuador", "Egypt", "El Salvador",
    "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland",
    "France", "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Guatemala",
    "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Hungary", "Iceland", "India",
    "Indonesia", "Iran", "Iraq", "Ireland", "Israel", "Italy", "Ivory Coast", "Jamaica",
    "Japan", "Jordan", "Kazakhstan", "Kenya", "Kosovo", "Kuwait", "Kyrgyzstan", "Laos",
    "Latvia", "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania",
    "Luxembourg", "Madagascar", "Malawi", "Malaysia", "Maldives", "Mali", "Malta",
    "Mauritania", "Mauritius", "Mexico", "Moldova", "Monaco", "Mongolia", "Montenegro",
    "Morocco", "Mozambique", "Myanmar", "Namibia", "Nepal", "Netherlands", "New Zealand",
    "Nicaragua", "Niger", "Nigeria", "North Macedonia", "Norway", "Oman", "Pakistan",
    "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines", "Poland",
    "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "San Marino", "Saudi Arabia",
    "Senegal", "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia",
    "Somalia", "South Africa", "South Korea", "South Sudan", "Spain", "Sri Lanka", "Sudan",
    "Suriname", "Sweden", "Switzerland", "Syria", "Taiwan", "Tajikistan", "Tanzania",
    "Thailand", "Togo", "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Uganda",
    "Ukraine", "United Arab Emirates", "United Kingdom", "United States", "Uruguay",
    "Uzbekistan", "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe",
]

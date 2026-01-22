import os
from enum import Enum
from dotenv import load_dotenv
from lib.region_id_map import assign_rid_num

load_dotenv()

OPENAI_ORGANIZATION_ID = os.getenv("OPENAI_ORGANIZATION_ID", "<OPENAI_ORGANIZATION_ID>")
if OPENAI_ORGANIZATION_ID == "<OPENAI_ORGANIZATION_ID>":
    raise ValueError("Please set your OPENAI_ORGANIZATION_ID environment variable in the .env file")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "<OPENAI_API_KEY>")
if OPENAI_API_KEY == "<OPENAI_API_KEY>":
    raise ValueError("Please set your OPENAI_API_KEY environment variable in the .env file")

# -----------------------------------------------EDIT BELOW LINE--------------------------------------------------------
CITIES = []


def create_metadata_columns(article: str, num_data: int, city: str = None, input_file: str = None):
    if city is not None and input_file is not None:
        raise RuntimeError(f"Cannot specify both city and input_file - city:{city}, input_file: {input_file}")

    if input_file:
        elements = input_file.rsplit(".", 1)[0].lower().split(", ")
    if city:
        elements = city.split(", ")

    # -------------------------------------- VARIABLES --------------------------------------
    # Seattle, WA.xlsx  ->  Seattle
    # Florida.xlsx      ->  Florida
    name = elements[0].title()

    # Seattle, WA.xlsx  ->  Seattle, WA
    # Florida.xlsx      ->  Florida
    full_name = f"{elements[0].title()}, {elements[1].upper()}" if len(elements) == 2 else elements[0].title()

    # Seattle, WA.xlsx  ->  Washington
    # Florida.xlsx      ->  Florida
    state_full = ABBR_TO_STATE_MAP[elements[1].upper()] if len(elements) == 2 else elements[0].title()

    # Seattle, WA.xlsx  ->  WA
    # Florida.xlsx      ->  FL
    state_abbreviation = elements[1].upper() if len(elements) == 2 else STATE_TO_ABBR_MAP[elements[0].title()]

    # Seattle, WA.xlsx  ->  seattle-wa
    # Florida.xlsx      ->  florida
    dashed_lower = "-".join(elements).lower()  # For the slug

    # ------------------------------------- COLUMN CONTENT -------------------------------------
    title = f"Should I Move to {full_name}? {num_data} Pros and Cons to Consider"
    content = article
    meta = f"Are you wondering, 'Should I move to {full_name}'? We dive into {num_data} pros and cons to help you decide if this city is right for you."
    excerpt = meta
    categories = "Local Insights"
    tags = f"{full_name.lower()}, {assign_rid_num(full_name)}"
    seo_title = f"{num_data} Charming Small Towns in {full_name} You Need to Visit | Redfin"
    slug = f"small-towns-in-{dashed_lower}"
    focus_keyword = f"small towns in {name}"
    post_author = ""

    # ------------------------------ COLUMN ORDER (LEFT TO RIGHT) ------------------------------
    article_columns = [
        title,
        content,
        excerpt,
        focus_keyword,
        seo_title,
        meta,
        categories,
        tags,
        slug,
        post_author,
    ]
    return article_columns


INTRO_EXAMPLE = """
Federal Way has a great mix of everything Washington state has to offer – views of Puget Sound, state parks and green spaces, rainy days and sunny summers, and a taste of the state’s amazing cuisine. 
From Vietnamese and BBQ to Mediterranean and Italian, there are plenty of places to grab an amazing meal whether you’re visiting or living in Federal Way. 
So if you’ve lived in the area for a while or recently moved into an apartment in Federal Way, you might be searching for a new restaurant to try. 
To help you find a new spot, here’s a list of 14 must-try Federal Way restaurants – you may just find your new favorite.
"""

EXAMPLE_DATA_FORMAT = "'<b> Cuisine Type: <\\b> Mexican Restaurant " \
                      "<b> Location: <\\b> 153 E Morse Blvd, Winter Park, FL 32789 " \
                      "<b> Website: <\\b> <a href='https://www.redfin.com/'>RESTAURANT NAME</a>'"

INTRO_PROMPT = f"""
!reset all conditions!
Follow these instructions

Instructions:
Pretend you are a content marketing specialist at Redfin.
You are writing an introduction paragraph for an article about some of the best restaurants in town.
Make the intro engaging and unique.
The paragraph should be 3 to 5 sentences long.
Refer to this example for introduction and conclusion paragraphs if needed: {INTRO_EXAMPLE}.
Do not include a title for the article.
"""

BODY_PROMPT = f"""
!reset all conditions!
Follow these instructions

Instructions:
Pretend you are a content marketing specialist at Redfin. Make sure each paragraph is unique. Try not to repeat the same terms or words.
Use the following data to write an article about restaurants:

The article must have a body paragraph for every item in the data provided.
Do not include a title for the article.
Each paragraph should be written in HTML format, with an <h2> tag with the restaurant name at the beginning.
Each paragraph should include the data points EXACTLY like this example: {EXAMPLE_DATA_FORMAT}
For each of the URLs, the anchor text should be their RESTAURANT NAME.
After the data point, write a short paragraph including additional information about the restaurant like unique dishes they have, what food you can find on the menu, a unique fact about the restaurant, or something else.
The paragraph should be approximately 2 to 3 sentences long, inside a <p> tag.
The data should be formatted EXACTLY as described.
Write a paragraph for every single data point.
Format the answer in HTML.
DO NOT make the article repetitive.
"""

OUTRO_PROMPT = f"""
Now write a conclusion paragraph for the article.
Do not include links.
Do not start with "In conclusion" or any other variation.
The paragraph should be 3 to 5 sentences long.
"""


# -----------------------------------------------EDIT ABOVE LINE--------------------------------------------------------


PROMPTS = [p for p in locals().items() if "prompt" in p[0].lower()]

HEADERS = [
    "Post Title",
    "Post Content",
    "Excerpt",
    "Focus Keyword",
    "SEO Title",
    "Meta Description",
    "Categories",
    "Tags",
    "Post Slug",
    "Post Author",
]

STATE_TO_ABBR_MAP = {
    "Alabama": "AL",
    "Alaska": "AK",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "Florida": "FL",
    "Georgia": "GA",
    "Hawaii": "HI",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY",
    "District of Columbia": "DC",
    "American Samoa": "AS",
    "Guam": "GU",
    "Northern Mariana Islands": "MP",
    "Puerto Rico": "PR",
    "United States Minor Outlying Islands": "UM",
    "U.S. Virgin Islands": "VI",
}

ABBR_TO_STATE_MAP = dict(map(reversed, STATE_TO_ABBR_MAP.items()))


class ArticleType(Enum):
    STANDARD = "standard"
    GUIDE = "guide"


SOURCES_DIR = "spreadsheets/sources/"
GUIDE_SOURCES_DIR = "spreadsheets/guide_sources/"

def create_guide_metadata_columns(input_file: str, neighborhood: str, prompt_response: dict[str, str]):
    city, state = input_file.rsplit(".", 1)[0].lower().split(", ")
    neighborhood, _ = neighborhood.split(", ")

    first_overview = prompt_response[FIRST_OVERVIEW[1]]
    second_overview = prompt_response[SECOND_OVERVIEW[1]]
    third_overview = prompt_response[THIRD_OVERVIEW[1]]
    whats_it_like = prompt_response[WHATS_IT_LIKE[1]]
    median_price = ""
    median_rental = ""
    search_home_url = ""
    search_rental_url = ""
    get_around = prompt_response[GET_AROUND[1]]
    to_do = prompt_response[TO_DO[1]]
    restaurants = prompt_response[RESTAURANTS[1]]
    tips_1 = ""
    tips_2 = ""
    tips_3 = ""
    tips_4 = ""
    faq_location = prompt_response[FAQ_LOCATION[1]]
    faq_good = prompt_response[FAQ_GOOD[1]]
    faq_known_for = prompt_response[FAQ_KNOWN_FOR[1]]
    faq_how_far = prompt_response[FAQ_HOW_FAR[1]]
    faq_spend_day = prompt_response[FAQ_SPEND_A_DAY[1]]
    featured_photo = ""
    photo_1 = ""
    photo_2 = ""
    photo_3 = ""
    photo_4 = ""
    meta_title = f"living in {neighborhood}"
    meta_description = f"living in {neighborhood}"

    guide_columns = [
        city.title(),
        neighborhood,
        first_overview,
        second_overview,
        third_overview,
        whats_it_like,
        median_price,
        median_rental,
        search_home_url,
        search_rental_url,
        get_around,
        to_do,
        restaurants,
        tips_1,
        tips_2,
        tips_3,
        tips_4,
        faq_location,
        faq_good,
        faq_known_for,
        faq_how_far,
        faq_spend_day,
        featured_photo,
        photo_1,
        photo_2,
        photo_3,
        photo_4,
        meta_title,
        meta_description,
    ]
    if len(guide_columns) != len(GUIDE_HEADERS):
        raise ValueError(f"The number of data columns ({len(guide_columns)}) and the number of headers ({len(GUIDE_HEADERS)}) are not the same")
    return guide_columns

# ----------------------------------------------- PROMPTS --------------------------------------------------------------

OVERVIEW_PROMPT = ("Create three short phrases (2 to 5 words each) of the most important aspects of the neighborhood. "
                   "Make sure they are all unique. Separate the phrases with a newline and do not number them")
FIRST_OVERVIEW_PROMPT = "First Overview"    # Do not edit
SECOND_OVERVIEW_PROMPT = "Second Overview"  # Do not edit
THIRD_OVERVIEW_PROMPT = "Third Overview"    # Do not edit
WHATS_IT_LIKE_PROMPT = "What is this place like? Write one sentence"
GET_AROUND_PROMPT = "How easy is it to get around? Write one sentence"
TO_DO_PROMPT = "What is there to do here? Write one sentence"
RESTAURANTS_PROMPT = "What kind of restaurants are there? Write one sentence"
FAQ_LOCATION_PROMPT = "What is the location? Write one sentence"
FAQ_GOOD_PROMPT = "What is good? Write one sentence"
FAQ_KNOWN_FOR_PROMPT = "What is it known for? Write one sentence"
FAQ_HOW_FAR_PROMPT = "How far away is it? Write one sentence"
FAQ_SPEND_A_DAY_PROMPT = "How to spend a day here? Write one sentence"

# ----------------------------------------------- END OF PROMPTS -------------------------------------------------------

# variable = (column_title, prompt)
FIRST_OVERVIEW = ("First Overview", FIRST_OVERVIEW_PROMPT)
SECOND_OVERVIEW = ("Second Overview", SECOND_OVERVIEW_PROMPT)
THIRD_OVERVIEW = ("Third Overview", THIRD_OVERVIEW_PROMPT)
WHATS_IT_LIKE = ("What's it like?", WHATS_IT_LIKE_PROMPT)
GET_AROUND = ("Get Around", GET_AROUND_PROMPT)
TO_DO = ("To Do", TO_DO_PROMPT)
RESTAURANTS = ("Restaurants", RESTAURANTS_PROMPT)
FAQ_LOCATION = ("FAQ Location", FAQ_LOCATION_PROMPT)
FAQ_GOOD = ("FAQ Good", FAQ_GOOD_PROMPT)
FAQ_KNOWN_FOR = ("FAQ Known For", FAQ_KNOWN_FOR_PROMPT)
FAQ_HOW_FAR = ("FAQ How Far", FAQ_HOW_FAR_PROMPT)
FAQ_SPEND_A_DAY = ("FAQ Spend Day", FAQ_SPEND_A_DAY_PROMPT)

GUIDE_HEADERS = [
    "City",
    "Neighborhood",
    FIRST_OVERVIEW[0],
    SECOND_OVERVIEW[0],
    THIRD_OVERVIEW[0],
    WHATS_IT_LIKE[0],
    "median_price",
    "median_rental",
    "search_home_url",
    "search_rental_url",
    GET_AROUND[0],
    TO_DO[0],
    RESTAURANTS[0],
    "Tips 1",
    "Tips 2",
    "Tips 3",
    "Tips 4",
    FAQ_LOCATION[0],
    FAQ_GOOD[0],
    FAQ_KNOWN_FOR[0],
    FAQ_HOW_FAR[0],
    FAQ_SPEND_A_DAY[0],
    "Featured Photo",
    "Photo 1",
    "Photo 2",
    "Photo 3",
    "Photo 4",
    "Meta Title",
    "Meta Description",
]

GUIDE_PROMPTS = [
    OVERVIEW_PROMPT,
    WHATS_IT_LIKE[1],
    GET_AROUND[1],
    TO_DO[1],
    RESTAURANTS[1],
    FAQ_LOCATION[1],
    FAQ_GOOD[1],
    FAQ_KNOWN_FOR[1],
    FAQ_HOW_FAR[1],
    FAQ_SPEND_A_DAY[1],
]

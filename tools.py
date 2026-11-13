"""Local tools that Gemini can call during a voice conversation."""


STORE_HOURS = {
    "chicago": {
        "monday": "nine AM to six PM",
        "tuesday": "nine AM to six PM",
        "wednesday": "nine AM to six PM",
        "thursday": "nine AM to six PM",
        "friday": "nine AM to six PM",
        "saturday": "ten AM to four PM",
        "sunday": "closed",
    },
    "new york": {
        "monday": "eight AM to seven PM",
        "tuesday": "eight AM to seven PM",
        "wednesday": "eight AM to seven PM",
        "thursday": "eight AM to seven PM",
        "friday": "eight AM to seven PM",
        "saturday": "nine AM to five PM",
        "sunday": "ten AM to three PM",
    },
    "san francisco": {
        "monday": "nine AM to five PM",
        "tuesday": "nine AM to five PM",
        "wednesday": "nine AM to five PM",
        "thursday": "nine AM to five PM",
        "friday": "nine AM to five PM",
        "saturday": "closed",
        "sunday": "closed",
    },
}

LOCATION_ALIASES = {
    "nyc": "new york",
    "new york city": "new york",
    "sf": "san francisco",
}


def get_store_hours(location: str, day_of_week: str) -> str:
    """Get business hours for a store on a particular day.

    Args:
        location: Store city, such as Chicago, New York, or San Francisco.
        day_of_week: Day whose opening hours the caller wants to know.

    Returns:
        A voice-friendly sentence describing the store hours.
    """
    print(
        "Tool called: get_store_hours"
        f"(location={location}, day_of_week={day_of_week})"
    )

    normalized_location = location.strip().lower()
    normalized_location = LOCATION_ALIASES.get(
        normalized_location, normalized_location
    )
    normalized_day = day_of_week.strip().lower()

    if normalized_location not in STORE_HOURS:
        available_locations = ", ".join(
            city.title() for city in STORE_HOURS
        )
        return (
            f"I could not find a store in {location}. "
            f"Available locations are {available_locations}."
        )

    if normalized_day not in STORE_HOURS[normalized_location]:
        return f"I could not recognize the day {day_of_week}."

    hours = STORE_HOURS[normalized_location][normalized_day]
    store_name = normalized_location.title()
    day_name = normalized_day.title()
    return f"The {store_name} store is {hours} on {day_name}."

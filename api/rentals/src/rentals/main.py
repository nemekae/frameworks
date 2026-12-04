from fastapi import FastAPI, Cookie, Header, status, HTTPException, Response, Query  # noqa: I001
from fastapi.staticfiles import StaticFiles
from importlib import import_module
from pathlib import Path
from typing import cast, Annotated, Literal
from pydantic import Field, BaseModel, field_validator, StringConstraints


try:
    add_scalar_reference = import_module("scalar_fastapi").add_scalar_reference
except ImportError:
    add_scalar_reference = None

app = FastAPI(
    title="Rent a Room API", 
    description="Book a stay in a room", 
    version="1.0.0", 
    contact={"name": "www.n3e.com", "email": "nemekae@n3e.com"}
)

# Get the directory containing main.py
BASE_DIR = Path(__file__).resolve().parent

# Mount the assets directory
app.mount(
    "/assets",
    StaticFiles(directory=BASE_DIR / "assets"),
    name="assets"
)

house = {
    "id": 2,
    "name": "Spacious House",
    "price": 200,
    "bedrooms": 4,
    "bathrooms": 3,
    "location": "Suburbs",
    "amenities": ["Wi-Fi", "Air Conditioning", "Garden"],
    "availability": True,
}
studio = {
    "id": 3,
    "name": "Modern Studio",
    "price": 80,
    "bedrooms": 1,
    "bathrooms": 1,
    "location": "City Center",
    "amenities": ["Wi-Fi", "Air Conditioning"],
    "availability": True,
}
apartment = {
    "id": 1,
    "name": "Cozy Apartment",
    "price": 100,
    "bedrooms": 2,
    "bathrooms": 1,
    "location": "Downtown",
    "amenities": ["Wi-Fi", "Air Conditioning", "Kitchen"],
    "availability": True,
}

rooms = [studio, apartment, house]

class AppCookies(BaseModel):
    theme: Literal["light", "dark"] = Field(default="dark")
    language: Literal["en", "es", "fr"] = "en"

class AppHeaders(BaseModel):
    user_agent: str | None

class RoomQueryParams(BaseModel):
    price: int | None = Field(
        default=None, 
        ge=10, 
        le=10000
    )

    search: Annotated[str | None, StringConstraints(to_lower=True)] = Field(
        default=None,
        min_length=3,
        max_length=10,
        title="Search term",
        description="Provide a keyword to look for within the room's title",
    )

    @field_validator("search")
    @classmethod
   # Annotated and AfterValidator are used to validates data
    def fail_if_funny(cls, search: str) -> str:
        if "lol" in search:
            raise ValueError("No funny business allowed")
        return search 

# Let define out routes and endpoints
@app.get("/", status_code=status.HTTP_200_OK)
def root(app_cookies: Annotated[AppCookies, Cookie()],
         headers: Annotated[AppHeaders, Header()]
         ):

    greetings = {
        "en": "Welcome to Rent a Room",
        "es": "Bienvenido a Rent a Room",
        "fr": "Bienvenue a Rent a Room"
    }
    greeting = greetings.get(app_cookies.language)
    return {"message": greeting, "user_agent": headers.user_agent}


@app.get("/rooms", status_code=status.HTTP_200_OK)
def check_rooms(params: Annotated[RoomQueryParams, Query()]):
    if params.price:
        result = [  room for room in rooms
                    if cast(int, room["price"]) <= params.price]
    if params.search:
        result = [  room for room in rooms
                    if str(params.search).lower() in str(room["name"]).lower()]
    return result

# using the path parameter 
@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK)
def get_rooms(room_id: int):
    for room in rooms:
        if room["id"] == room_id:
            return room 
        
    raise HTTPException(
        detail="Room not found",
        status_code=status.HTTP_404_NOT_FOUND
    )

@app.get("/preferences", status_code=status.HTTP_200_OK, tags=["preferences"])
def set_preferences(response: Response):
    app_cookies = AppCookies()
    response.set_cookie(key="theme", value=app_cookies.theme)
    response.set_cookie(key="language", value=app_cookies.language)
    return {"message": "Preferences updated"}

# Add Scalar documentation
if add_scalar_reference is not None:
    add_scalar_reference(app)

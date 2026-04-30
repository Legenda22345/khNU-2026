from pydantic import BaseModel

class Settings(BaseModel):
    APPLICATION_VERSION: str = "1.0.0"
    TEST_MODE: bool = True
"""Manage application settings (config)."""

# %% IMPORTS

from pydantic import Field
from pydantic_settings import BaseSettings

# %% SETTINGS


class Settings(BaseSettings):
    """Main settings of the application."""

    # Core settings
    project_id: str = Field(..., description="The ID of the Google Cloud project.")
    engine_id: str = Field(..., description="The ID of the Gemini Enterprise instance.")
    location: str = Field(
        "global", description="The location of Gemini Enterprise (e.g., 'global', 'us', 'eu')."
    )

    # Answer settings
    language_code: str = Field("en", description="Language code for the generated answer.")
    include_citations: bool = Field(True, description="Include citations in the answer.")
    preamble: str | None = Field(
        "Give a detailed answer.", description="Preamble to guide the answer model."
    )

    # Command-Line settings
    use_pager: bool = Field(True, description="Use pager to display long content on screen.")
    query: str | None = Field(None, description="The user query (None for interactive mode).")
    verbose: bool = Field(False, description="Enable verbose mode to display settings on startup.")

"""Main of the application."""

# %% IMPORTS

from pydantic_settings import CliApp

from gemini_enterprise_cli.application import Application

# %% FUNCTIONS


def main():
    """Main function."""
    CliApp.run(Application)


# %% ENTRY POINTS

if __name__ == "__main__":
    main()

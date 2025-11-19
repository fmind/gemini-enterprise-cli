"""Application of the project."""

# %% IMPORTS

from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    CliSettingsSource,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)

from gemini_enterprise_cli.interfaces import CLI
from gemini_enterprise_cli.settings import Settings

# %% APPLICATIONS


class Application(Settings, cli_implicit_flags=True, cli_kebab_case=True):
    """Bring the power of Gemini Enterprise to the command line."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="GEMINI_ENTERPRISE_CLI_",
        cli_shortcuts={"query": "q"},
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        """Customize the settings sources to add support for a TOML config file."""
        return (
            init_settings,
            CliSettingsSource(settings_cls, cli_parse_args=True),
            dotenv_settings,
            env_settings,
            TomlConfigSettingsSource(
                settings_cls, toml_file=Path.home() / ".gemini-enterprise-cli" / "config.toml"
            ),
            file_secret_settings,
        )

    def cli_cmd(self) -> None:
        """Run CLI app with settings."""
        if self.verbose:
            print(self.model_dump_json(indent=2))
        CLI(settings=self).run(self.query)

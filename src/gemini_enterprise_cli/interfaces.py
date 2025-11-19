"""Manage application interfaces (frontend)."""

# %% IMPORTS

from typing import Sequence

from google.cloud import discoveryengine_v1 as discoveryengine
from prompt_toolkit import PromptSession
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.text import Text

from gemini_enterprise_cli.services import GeminiEnterprise
from gemini_enterprise_cli.settings import Settings

# %% INTERFACES


class CLI:
    """Handle both direct queries and interactive sessions."""

    def __init__(self, settings: Settings):
        self.console = Console()
        self.settings = settings
        self.gemini_enterprise = GeminiEnterprise(settings=settings)

    def _process_query(self, query: str) -> discoveryengine.Answer:
        """Processes a single query and returns the answer."""
        with self.console.status("Thinking ..."):
            return self.gemini_enterprise.answer(query)

    def _get_reference_info(self, ref: discoveryengine.Answer.Reference) -> tuple[str, str]:
        """Extracts title and URI from a reference."""
        info = (
            ref.unstructured_document_info
            or ref.structured_document_info
            or (ref.chunk_info and ref.chunk_info.document_metadata)
        )
        title = str((info and info.title) or "No Title")
        uri = str((info and info.uri) or "No URI available")
        return title, uri

    def _display_references(self, references: Sequence[discoveryengine.Answer.Reference]):
        """De-duplicates and displays references in a panel."""
        if not references:
            return
        # Use a dictionary to maintain order and de-duplicate by URI
        unique_references_map: dict[str, tuple[str, str]] = {}
        for ref in references:
            title, uri = self._get_reference_info(ref)
            if uri not in unique_references_map:
                unique_references_map[uri] = (title, uri)
        if not unique_references_map:
            return
        texts = [
            Text.assemble(
                Text(f"- {title}: ", style="green"),
                Text(uri, style=f"link {uri}"),
                no_wrap=True,
            )
            for title, uri in unique_references_map.values()
        ]
        references_text = Text("\n").join(texts)
        self.console.print(
            Panel(
                references_text,
                title="Sources",
                title_align="left",
                border_style="dim",
                expand=True,
            )
        )

    def run(self, query: str | None = None):
        """Runs a direct query or starts an interactive session."""
        if query:
            answer = self._process_query(query)
            self.display_answer(answer, is_interactive=False)
        else:
            self.interactive_session()

    def interactive_session(self):
        """Starts an interactive session."""
        self.console.print("Starting interactive mode. Press Ctrl+C to exit.")
        session = PromptSession()
        while True:
            try:
                user_input = session.prompt("gemini-enterprise> ")
                if not user_input.strip():
                    continue
                answer = self._process_query(user_input)
                self.display_answer(answer, is_interactive=True)
            except (EOFError, KeyboardInterrupt):
                break
        self.console.print("\nExiting interactive mode.")

    def display_answer(self, answer: discoveryengine.Answer, is_interactive: bool = False):
        """Displays the answer from a response."""

        def display_content():
            """Displays the answer content."""
            if not answer or not answer.answer_text:
                self.console.print(Markdown("No answer text available."))
                return

            self.console.print(Markdown(answer.answer_text))
            self._display_references(answer.references)

        if self.settings.use_pager and not is_interactive:
            with self.console.pager(styles=True):
                display_content()
        else:
            display_content()

"""Manage application services (backend)."""

# %% IMPORTS

from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as discoveryengine

from gemini_enterprise_cli.settings import Settings

# %% SERVICES


class GeminiEnterprise:
    """A service for interacting with Gemini Enterprise."""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.session: str | None = None  # lazy
        self.client_options = (
            ClientOptions(api_endpoint=f"{settings.location}-discoveryengine.googleapis.com")
            if settings.location != "global"
            else None
        )
        self.project_config = (
            f"projects/{self.settings.project_id}/locations/{self.settings.location}"
        )
        self.collection_config = f"{self.project_config}/collections/default_collection"
        self.engine_config = f"{self.collection_config}/engines/{self.settings.engine_id}"
        self.serving_config = f"{self.engine_config}/servingConfigs/default_serving_config"
        self.conversation_client = discoveryengine.ConversationalSearchServiceClient(
            client_options=self.client_options
        )
        self.answer_generation_spec = discoveryengine.AnswerQueryRequest.AnswerGenerationSpec(
            answer_language_code=self.settings.language_code,
            include_citations=self.settings.include_citations,
            prompt_spec=discoveryengine.AnswerQueryRequest.AnswerGenerationSpec.PromptSpec(
                preamble=self.settings.preamble
            ),
        )

    def answer(self, query: str) -> discoveryengine.Answer:
        """Handles conversational search using the Answer API."""
        # https://docs.cloud.google.com/gemini/enterprise/docs/answer
        session = self.session or f"{self.engine_config}/sessions/-"
        request = discoveryengine.AnswerQueryRequest(
            session=session,
            serving_config=self.serving_config,
            query=discoveryengine.Query(text=query),
            answer_generation_spec=self.answer_generation_spec,
        )
        response = self.conversation_client.answer_query(request)
        if self.session is None:  # assign session ID (lazy)
            self.session = response.session.name
        return response.answer

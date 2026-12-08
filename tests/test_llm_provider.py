from app.core.config import settings
from app.core.llm_provider import LLMProvider
from app.core.logging import get_logger

logger = get_logger(__name__)


def test_nvidia_model():
    provider = LLMProvider(
        model=settings.NVIDIA_MODEL,
        model_provider="nvidia",
        api_key=settings.NVIDIA_API_KEY,
        temperature=1,
        top_p=0.95,
        max_completion_tokens=16384,
    )
    llm = provider.get_model()
    response = llm.invoke(
        "Say hello in one short sentence.",
        chat_template_kwargs={"enable_thinking": True},
    )
    logger.info("Response: %s", response.content)
    assert response.content


def test_nvidia_bolt_model():
    provider = LLMProvider(
        model=settings.NVIDIA_BOLT_MODEL,
        model_provider="nvidia",
        api_key=settings.NVIDIA_BOLT_API_KEY,
        temperature=1,
        top_p=0.95,
        max_completion_tokens=1024,
    )
    llm = provider.get_model()
    response = llm.invoke(
        "Which number is larger, 9.11 or 9.8?",
        seed=42,
        parallel_tool_calls=True,
        chat_template_kwargs={"enable_thinking": True},
    )
    logger.info("Bolt Response: %s", response.content)
    assert response.content


if __name__ == "__main__":
    test_nvidia_model()
    test_nvidia_bolt_model()

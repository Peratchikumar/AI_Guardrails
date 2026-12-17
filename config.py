from guardrails import Guard, OnFailAction

from guardrails_ai.detect_pii import DetectPII
from guardrails_ai.toxic_language import ToxicLanguage


guard = Guard(
    id="hr-input-guard",
    name="hr-input-guard"
)


# =========================
# INPUT VALIDATORS
# =========================

guard.use(
    DetectPII(
        pii_entities="pii",
        on_fail=OnFailAction.EXCEPTION,
        use_local=True
    ),
    on="messages"
)


# =========================
# OUTPUT VALIDATORS
# =========================

guard.use(
    DetectPII(
        pii_entities="pii",
        on_fail=OnFailAction.EXCEPTION,
        use_local=True
    ),
    on="output"
)

guard.use(
    ToxicLanguage(
        threshold=0.1,
        validation_method="sentence",
        on_fail=OnFailAction.EXCEPTION
    ),
    on="output"
)
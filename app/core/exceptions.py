class PathwayAIError(Exception):
    pass


class ProfileExtractionError(PathwayAIError):
    pass


class LLMConnectionError(ProfileExtractionError):
    pass


class LLMResponseError(ProfileExtractionError):
    pass


class ProfileValidationError(ProfileExtractionError):
    pass

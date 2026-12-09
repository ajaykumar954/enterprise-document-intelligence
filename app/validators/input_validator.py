from pydantic import (
    BaseModel,
    field_validator
)

import re


class QueryInput(BaseModel):

    query: str

    @field_validator("query")
    @classmethod
    def validate_query(cls, value):

        value = value.strip()

        # Empty query
        if not value:
            raise ValueError(
                "Query cannot be empty."
            )

        # Minimum length
        if len(value) < 3:
            raise ValueError(
                "Query must contain at least 3 characters."
            )

        # Maximum length
        if len(value) > 1000:
            raise ValueError(
                "Query cannot exceed 1000 characters."
            )

        # Must contain at least one letter
        if not re.search(
            r"[a-zA-Z]",
            value
        ):
            raise ValueError(
                "Query must contain text."
            )

        return value
"""Project public JSON inside the database, before it consumes transfer allowance."""

from typing import Any

from sqlalchemy import JSON, cast, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Session, with_expression
from sqlalchemy.sql.elements import ColumnElement

from vindex.db import Job, Observation


def public_data(session: Session, model: type[Job] | type[Observation]):
    expression: ColumnElement[Any]
    if session.get_bind().dialect.name == "postgresql":
        expression = cast(cast(model.data, JSONB).op("-")("raw"), JSON)
    else:
        expression = func.json_remove(model.data, "$.raw", type_=JSON)
    return with_expression(model.data, expression)

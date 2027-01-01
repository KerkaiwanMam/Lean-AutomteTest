"""JSON Schema checks for API responses, driven by the OpenAPI contract the application publishes (Module 13 §8).

The library knows nothing about HTTP: the suite fetches /api/openapi.json and hands it over, so the
rules below can be unit-tested without a server. It needs ``pip install jsonschema``.
"""
from copy import deepcopy

from jsonschema import Draft202012Validator
from robot.api import logger
from robot.api.deco import keyword, library


def openapi_to_json_schema(node):
    """OpenAPI 3.0 writes "may be null" as ``nullable: true``, which JSON Schema does not know.

    Without this step a null value that the contract allows would be reported as an error.
    """
    if isinstance(node, dict):
        node = {key: openapi_to_json_schema(value) for key, value in node.items()}
        if node.pop("nullable", False) and isinstance(node.get("type"), str):
            node["type"] = [node["type"], "null"]
        return node
    if isinstance(node, list):
        return [openapi_to_json_schema(item) for item in node]
    return node


def schema_errors(contract: dict, schema_name: str, data) -> list[str]:
    """Every difference between ``data`` and the named schema, as ``path: message``."""
    schemas = contract["components"]["schemas"]
    if schema_name not in schemas:
        raise ValueError(f"Schema '{schema_name}' is not in the contract. Available: {', '.join(sorted(schemas))}")
    schema = {"$ref": f"#/components/schemas/{schema_name}", "components": contract["components"]}
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
    return [f"{e.json_path}: {e.message}" for e in errors]


@library(scope="GLOBAL", auto_keywords=False)
class ContractLibrary:
    def __init__(self):
        self._contract = None

    @keyword("Use Api Contract")
    def use_api_contract(self, openapi: dict):
        """Stores the OpenAPI document (a dictionary) that later checks compare against."""
        self._contract = openapi_to_json_schema(deepcopy(openapi))
        logger.info(f"Contract loaded: {', '.join(sorted(self._contract['components']['schemas']))}")

    @keyword("Json Should Match Schema")
    def json_should_match_schema(self, data, schema_name: str):
        """Fails with ALL differences at once, so one run tells the developer everything that changed."""
        if self._contract is None:
            raise RuntimeError("Call 'Use Api Contract' first (Suite Setup).")
        errors = schema_errors(self._contract, schema_name, data)
        if errors:
            raise AssertionError(f"Response does not match schema '{schema_name}' ({len(errors)} problem(s)):\n" + "\n".join(errors))

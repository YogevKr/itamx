import pytest

from itamx.client import MatrixAPIError, _raise_on_api_error


def test_passes_through_normal_body():
    body = {"solutionList": {"solutions": []}}
    assert _raise_on_api_error(body) is body


def test_raises_on_inner_error():
    body = {
        "error": {
            "code": 400,
            "status": "INVALID_ARGUMENT",
            "message": 'Unknown name "internalUser" at \'inputs\': Cannot find field.',
        }
    }
    with pytest.raises(MatrixAPIError, match="400 INVALID_ARGUMENT"):
        _raise_on_api_error(body)

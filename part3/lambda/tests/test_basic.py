from part3.lambda.lambda_function import lambda_handler

def test_lambda_returns_200():
    resp = lambda_handler({}, {})
    assert resp["statusCode"] == 200

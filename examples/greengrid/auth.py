import os

import jwt
from fastapi import Header, HTTPException


def require_scope(required: str):
    tenant = os.environ["TENANT_ID"]
    audience = os.environ["API_CLIENT_ID"]
    if not tenant or not audience:
        raise ValueError("Set TENANT_ID and API_CLIENT_ID to the directory and API IDs")
    authority = f"https://login.microsoftonline.com/{tenant}"
    jwks = jwt.PyJWKClient(f"{authority}/discovery/v2.0/keys")

    def dependency(authorization: str = Header(default="")) -> dict:
        scheme, _, token = authorization.partition(" ")
        challenge = {"WWW-Authenticate": "Bearer"}
        if scheme.lower() != "bearer" or not token.strip():
            raise HTTPException(401, "Missing bearer token", headers=challenge)
        try:
            claims = jwt.decode(
                token,
                jwks.get_signing_key_from_jwt(token).key,
                algorithms=["RS256"],
                issuer=f"{authority}/v2.0",
                audience=audience,
                options={"require": ["exp", "tid", "oid"]},
            )
        except jwt.PyJWKClientConnectionError as exc:
            raise HTTPException(503, "Signing keys unavailable") from exc
        except jwt.PyJWTError as exc:
            raise HTTPException(401, "Invalid bearer token", headers=challenge) from exc
        if claims.get("ver") != "2.0" or claims["tid"] != tenant:
            raise HTTPException(401, "Unexpected issuer or version", headers=challenge)
        if required not in claims.get("scp", "").split():
            raise HTTPException(403, "Required scope is missing")
        return claims

    return dependency

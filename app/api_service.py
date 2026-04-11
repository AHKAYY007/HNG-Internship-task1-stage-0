from datetime import datetime, timezone
import httpx
from fastapi.responses import JSONResponse
from fastapi import status


GENDERIZE_URL = "https://api.genderize.io"


def error_response(message: str, status_code: int):
    return JSONResponse(
        status_code=status_code,
        content={"status": "error", "message": message},
    )


async def classify(name: str | None):

    if name is None or name.strip() == "":
        return error_response(
            "Missing or empty name parameter",
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    if not isinstance(name, str):
        return error_response(
            "Name must be a string",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        )

    try:
        async with httpx.AsyncClient(timeout=2.0) as client:
            response = await client.get(GENDERIZE_URL, params={"name": name})
        
        if response.status_code != 200:
            return error_response(
                "External API error", 
                status_code=status.HTTP_502_BAD_GATEWAY
            )

        data = response.json()

        gender = data.get("gender")
        probability = data.get("probability")
        count = data.get("count")

        if gender is None or count == 0:
            return error_response(
                "No prediction available for the provided name",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        sample_size = count
        is_confident = probability >= 0.7 and sample_size >= 100

        processed_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

        return {
            "status": "success",
            "data": {
                "name": name,
                "gender": gender,
                "probability": probability,
                "sample_size": sample_size,
                "is_confident": is_confident,
                "processed_at": processed_at
            }
        }

    except httpx.RequestError:
        return error_response(
            "Failed to connect to external API", 
            status_code=status.HTTP_502_BAD_GATEWAY
        )

    except Exception:
        return error_response(
            "Internal server error", 
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

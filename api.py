
import requests
import streamlit as st


def fetch_api(endpoint):
    """
    Fetch analytics data from the Express backend.
    """

    base_url = st.secrets["API_BASE_URL"].rstrip("/")
    api_token = st.secrets["API_TOKEN"]

    url = f"{base_url}/{endpoint}"

    headers = {
        "x-api-key": api_token
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        if result.get("status") != "success":
            raise Exception(result.get("message", "API request failed"))

        return result.get("data", {})

    except requests.exceptions.RequestException as error:
        st.error(f"API connection failed: {error}")
        return None

    except Exception as error:
        st.error(f"Error: {error}")
        return None

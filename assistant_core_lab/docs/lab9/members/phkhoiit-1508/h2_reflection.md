Our project follows dev/prod parity because every machine runs the API and the UI from the same Dockerfiles and compose.yaml, and only the .env file is different.
When I deployed a fresh clone on my laptop, both containers started without installing the packages on Windows, and my feedback was still there after the containers were recreated.

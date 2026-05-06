import argparse
import json
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def replace_env_value(env_path: Path, key: str, value: str) -> None:
    lines = env_path.read_text(encoding="utf-8").splitlines() if env_path.exists() else []
    replacement = f"{key}={value}"
    for index, line in enumerate(lines):
        if line.strip().startswith(f"{key}="):
            lines[index] = replacement
            break
    else:
        lines.append(replacement)
    env_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GOOGLE_OAUTH_TOKEN for .env")
    parser.add_argument("client_secret", help="Path to OAuth client_secret JSON")
    parser.add_argument("--write-env", action="store_true", help="Write token into .env")
    args = parser.parse_args()

    client_secret_path = Path(args.client_secret).expanduser().resolve()
    flow = InstalledAppFlow.from_client_secrets_file(str(client_secret_path), SCOPES)
    credentials = flow.run_local_server(port=0)
    token_json = credentials.to_json()

    if args.write_env:
        replace_env_value(Path(".env"), "GOOGLE_OAUTH_TOKEN", token_json)
        print("GOOGLE_OAUTH_TOKEN updated in .env")
    else:
        print(token_json)


if __name__ == "__main__":
    main()

from argparse import ArgumentParser

import uvicorn

from src.app import create_app
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"


def main(host: str, port: int) -> None:
    """Запустить приложение (точка входа).

    Args:
        host: Имя хоста.
        port: Порт.
    """
    uvicorn.run(create_app(), host=host, port=port)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--host", type=str, dest="host", default="127.0.0.1")
    parser.add_argument("--port", type=int, dest="port", default=8000)
    arguments = parser.parse_args()
    main(arguments.host, arguments.port)

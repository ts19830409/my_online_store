import server

HOST = "localhost"
PORT = 8080


def main():
    """Основная функция"""

    server.start(HOST, PORT)


if __name__ == "__main__":
    main()

from urllib.parse import parse_qs


def handle_post(post_data):
    form_data = parse_qs(post_data)
    for key, value in form_data.items():
        print(f"{key}: {value[0]}")

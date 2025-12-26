import requests
from tabulate import tabulate


def define_api_interface():
    print("\n--- Defining API Interface ---")

    api_url = "https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=009d53c224fd54304671532208b30070"
    supported_methods = ["GET"]

    print(f"API Endpoint: {api_url}")
    print(f"Supported Methods: {supported_methods}")


def remote_api_example():
    print("\n--- Remote API Examples ---")

    # 1. Agify API
    try:
        url_age = "https://api.agify.io/?name=michel"
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()

        print("\nAgify API Response (Predicted Age):")
        print(tabulate(data.items(), headers=["Field", "Value"], tablefmt="grid"))

    except requests.exceptions.RequestException as e:
        print("Error fetching Agify API:", e)

    # 2. CoinGecko API
    try:
        url_crypto = "https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-KyZcjN9YLZaiE73eVZAix63A"
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()

        print("\nCoinGecko API Response (Bitcoin Price in USD):")
        print(
            tabulate(
                crypto_data["bitcoin"].items(),
                headers=["Currency", "Price"],
                tablefmt="grid"
            )
        )

    except requests.exceptions.RequestException as e:
        print("Error fetching CoinGecko API:", e)

    # 3. COVID-19 API
    try:
        url_covid = "https://disease.sh/v3/covid-19/all"
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()

        print("\nCOVID-19 API Response (Global Stats):")
        print(tabulate(covid_data.items(), headers=["Field", "Value"], tablefmt="grid"))

    except requests.exceptions.RequestException as e:
        print("Error fetching COVID-19 API:", e)


def api_from_command_line():
    print("\n--- API from Command Line Example ---")

    try:
        post_id = int(input("Enter a post ID (1–100): "))

        if not 1 <= post_id <= 100:
            raise ValueError

        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url)
        response.raise_for_status()
        post = response.json()

        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"], tablefmt="grid"))

    except ValueError:
        print("Invalid input. Please enter a number between 1 and 100.")
    except requests.exceptions.RequestException as e:
        print("Error fetching post:", e)


def api_limits_example():
    print("\n--- API Limits Example ---")

    max_requests_per_minute = 5
    current_requests = 3

    print(f"Max requests allowed per minute: {max_requests_per_minute}")
    print(f"Current requests made: {current_requests}")

    if current_requests < max_requests_per_minute:
        print("You can make requests.")
    else:
        print("Request limit reached. Please wait.")


def api_for_js_spa():
    print("\n--- API in JavaScript SPA ---")

    example_js_code = """
fetch('https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-KyZcjN9YLZaiE73eVZAix63A')
  .then(response => response.json())
  .then(data => console.log('Bitcoin Price USD:', data.bitcoin.usd))
  .catch(error => console.error(error));
"""
    print("Example JS code:\n", example_js_code)


def api_on_action_js_spa():
    print("\n--- API on Action: JavaScript SPA Demo ---")

    html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin Price in USD</h2>

    <button onclick="fetchPrice()">Get Bitcoin Price</button>
    <div id="price">Click the button</div>

    <script>
        function fetchPrice() {
            fetch("https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-KyZcjN9YLZaiE73eVZAix63A")
                .then(response => response.json())
                .then(data => {
                    document.getElementById("price").innerText =
                        "Bitcoin Price: $" + data.bitcoin.usd;
                })
                .catch(error => {
                    document.getElementById("price").innerText = "Error fetching price";
                    console.error(error);
                });
        }
    </script>
</body>
</html>
"""

    file_name = "spa_api_demo.html"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"SPA demo HTML file created: {file_name}")
    print("Open it in a browser to see live API data.")


# ================= MAIN PROGRAM =================
if __name__ == "__main__":
    print("\n==== ENHANCED REAL-TIME API INTEGRATION IN PYTHON DEMO ====")

    define_api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()

    print("\n==== DEMO COMPLETED ====")
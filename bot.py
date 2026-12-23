import os, random
from playwright.sync_api import sync_playwright

URL = "https://mugilarasansekar.github.io/practice-shop/?utm_source=bot&utm_medium=test"
VISITS = int(os.environ.get("VISITS", "5"))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

def click(page, selector):
    page.wait_for_timeout(random.randint(1500, 4000))
    page.click(selector)

def visit(browser):
    context = browser.new_context(user_agent=UA)  # new context = new user
    page = context.new_page()
    page.goto(URL)
    page.wait_for_timeout(3000)
    step = "viewed only"
    if random.random() < 0.7:
        click(page, random.choice(["#add-to-cart", "#add-to-cart-tshirt"]))
        step = "added to cart"
        if random.random() < 0.5:
            click(page, "#begin-checkout")
            step = "began checkout"
            if random.random() < 0.6:
                click(page, "#purchase")
                step = "purchased"
    page.wait_for_timeout(8000)  # let GA4 send its hits
    context.close()
    return step

with sync_playwright() as p:
    browser = p.chromium.launch()
    for i in range(VISITS):
        print(i + 1, visit(browser))
    browser.close()

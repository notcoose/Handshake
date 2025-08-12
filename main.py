import nodriver
import random
import time
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("HANDSHAKE_EMAIL")
PASSWORD = os.getenv("HANDSHAKE_PASSWORD")

# TO-DO:
# need to ensure proper waiting (select -> error if page hasnt loaded yet)

async def main():
    browser = await nodriver.start()
    tab = await browser.get('https://app.joinhandshake.com/login')

    randomSleeping()
    print("finding email box")
    email_box = await tab.select("#email-address-identifier")

    randomSleeping()
    print("entering email")
    await email_box.send_keys(EMAIL)

    print("clicking next")
    next_button = await tab.select("#non-sso-email-form > div > button")
    await next_button.mouse_click()

    randomSleeping()
    print("selecting log in another way button")
    another_way_button = await tab.select("a[class='alternate-login-link link-as-button secondary']")

    await randomMovement(tab)
    randomSleeping()
    print("clicking log in another way")
    await another_way_button.mouse_click()

    randomSleeping()
    print("waiting for password box")
    password_box = await tab.select("#password")

    randomSleeping()
    print("entering password")
    await password_box.send_keys(PASSWORD)

    randomSleeping()
    print("clicking log in button")
    log_in_button = await tab.select("button[class='primary']")
    await log_in_button.mouse_click()

    time.sleep(15)

    print("stopping browser")
    browser.stop()
    
def randomSleeping():
    num = 3 + (random.random() * 10)
    print(f"sleeping {num} seconds")
    time.sleep(num)

async def randomMovement(tab):
    x = random.random() * 50
    y = random.random() * 50
    print(f"moving mouse by x: {x}, y: {y}")
    await tab.mouse_move(x, y)

async def randomScroll(tab):
    num_choice = random.choice([1, 2])
    num_scroll = random.randint(1, 75)

    if num_choice == 1:
        print(f"scrolling down {num_scroll}%")
        await tab.scroll_down(num_scroll)
    elif num_choice == 2:
        print(f"scrolling up {num_scroll}%")
        await tab.scroll_up(num_scroll)
    else:
        print(f"scrolling to bottom")
        await tab.scroll_bottom_reached()

if __name__ == '__main__':
    nodriver.loop().run_until_complete(main())
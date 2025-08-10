import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def twitter_main(msg: str):
    driver.get("https://x.com/")

    USERNAME = "iamPythBOT"
    PASSWORD = os.getenv("ENV_PASSWORD")

    # Sign in button
    driver.implicitly_wait(5)   # wait for the page to load completely, and return an error after t
    driver.find_element(By.LINK_TEXT, "Sign in").click()

    # Username Input
    driver.implicitly_wait(10)
    user_input = driver.find_element(By.CSS_SELECTOR, 'input[name="text"][autocomplete="username"]')
    user_input.send_keys(USERNAME)
    user_input.send_keys(Keys.ENTER)

    # Password Input
    driver.implicitly_wait(5)
    pw_input = driver.find_element(By.CSS_SELECTOR, 'input[name="password"]')
    pw_input.send_keys(PASSWORD)
    pw_input.send_keys(Keys.ENTER)

    # Post a message on Twitter
    post_input = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/div/div/div/div[1]/div/div/div/div/div/div[2]/div/div/div/div')))
    post_input.send_keys(msg)

    # Post button
    post_btn = driver.find_element(By.XPATH, '//span[contains(@class, "css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3") and text()="Post"]')
    post_btn.click()
    print("Posted successfully!")


# --------------------------------------------------------------------------------- #
# Speedtest Section.
def speedtest_result():
    driver.get("https://www.speedtest.net/")
    go_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//span[contains(@class, "start-text") and text()="Go"]')))
    go_btn.click()

    # Result ID
    result_id = ""
    while True:
        try:
            result_elem = wait.until(EC.visibility_of_element_located((By.XPATH, '//a[starts-with(@href, "/result/")]')))
        except TimeoutException:
            print("Element not found yet!")
            continue
        else:
            result_id += result_elem.text
            print("Element finally found!")
            break

    download = driver.find_element(By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')
    upload = driver.find_element(By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')
    ping = driver.find_element(By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[2]/div/span[2]/span')

    output_msg = (f"Hi! This is my Internet Connection Speed using Globe Prepaid Wifi Plan (700php)\n"
                  f"Download speed: {download.text}Mbps\n"
                  f"Upload speed: {upload.text}Mbps\n"
                  f"Ping: {ping.text}ms\n"
                  f"Result ID: {result_id}\n\n"
                  f"Automated by Python BOT using Selenium. :D")

    return output_msg


# Disable Chrome auto close
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)

# Run X and post Speedtest Result:
twitter_main(speedtest_result())

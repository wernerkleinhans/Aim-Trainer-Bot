import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
# Import ActionChains for the robust click method
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException

# 1. Configuration (Keep your selector here)
TARGET_SELECTOR = 'div.css-betiu1'
AIM_TEST_URL = "https://humanbenchmark.com/tests/aim"


def run_aim_bot_fast():
    """Initializes the browser and runs the aim bot loop with a fast loading strategy."""

    # --- STEP 1: Set Chrome Options for Eager Loading ---
    chrome_options = Options()
    # Set the page load strategy to 'eager'
    chrome_options.page_load_strategy = 'eager'

    try:
        # Initialize the WebDriver with the custom options
        # Ensure your ChromeDriver is accessible (e.g., in PATH)
        driver = webdriver.Chrome(options=chrome_options)

        print("Opening the AIM test page using EAGER load strategy...")
        driver.get(AIM_TEST_URL)

        # No sleep needed here, as the 'eager' strategy already ensures the DOM is ready.

        # --- STEP 2: Skip the Start Button (Optional, but often faster) ---
        # If the test starts by simply clicking the main area:
        try:
            # Click the body or the main container to start the game immediately
            driver.find_element(By.TAG_NAME, 'body').click()
            print("Attempted to start the test by clicking the body.")
        except:
            # Try clicking a known start button just in case
            try:
                start_button = driver.find_element(By.XPATH, "//button[text()='Start']")
                start_button.click()
                print("Clicked 'Start' button.")
            except NoSuchElementException:
                pass  # Already started or no button

        # 3. The Automation Loop (Using ActionChains for a robust click)
        print("Bot is active. Searching and clicking targets...")

        start_time = time.time()
        # Run for 30 seconds (or the length of the test)
        while time.time() - start_time < 30:
            try:
                # Find ALL elements that match the target selector
                targets = driver.find_elements(By.CSS_SELECTOR, TARGET_SELECTOR)

                if targets:
                    target_element = targets[0]

                    # Use ActionChains for a reliable click (Solution B from previous response)
                    ActionChains(driver).move_to_element(target_element).click().perform()

                    # NOTE: Do not add any time.sleep() here, as it will slow down the bot.

            except Exception:
                # Catch all errors silently and continue the loop for maximum speed
                pass

        print(f"Test duration reached. Final time: {time.time() - start_time:.2f}s.")

    except Exception as e:
        print(f"An initial error occurred: {e}")
    finally:
        if 'driver' in locals():
            print("Closing browser...")
            # driver.quit() # Keep this commented out if you want to see the score


if __name__ == "__main__":
    run_aim_bot_fast()
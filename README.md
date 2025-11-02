AimBot: Human Benchmark Automation Script
==============================================

This Python script is a simple automation bot designed to quickly find and click the targets in the Human Benchmark Aim Test using the Selenium library. It is configured for speed by using an "eager" page load strategy and a highly robust clicking mechanism.

FEATURES
--------
* Fast Page Loading: Uses Chrome's 'eager' page load strategy to ensure the Document Object Model (DOM) is ready quickly.
* Rapid Target Acquisition: The script continuously scans the page for the target element.
* Robust Clicking: Employs Selenium's ActionChains to precisely move the mouse to the target element before clicking, which is more reliable than a standard click in high-speed scenarios.
* Dedicated Test Duration: The bot runs for a fixed 30-second duration to complete the full test.


PREREQUISITES
-------------
Before running the script, ensure you have the following installed:

1.  Python 3
2.  Selenium Library:
    pip install selenium

3.  ChromeDriver:
    You need the correct ChromeDriver executable that matches your Google Chrome browser version. It must be accessible (e.g., placed in a directory that is included in your system's PATH).


CONFIGURATION
-------------
The key variables for the script are at the top of the file:

- TARGET_SELECTOR: The CSS selector for the target that appears in the Aim Test. (Currently: 'div.css-betiu1') If the website updates, you may need to change this selector.
- AIM_TEST_URL: The URL for the Human Benchmark Aim Test.


HOW TO RUN
----------
1. Save the code as a Python file (e.g., aim_bot.py).
2. Open your terminal or command prompt.
3. Run the script:

   python aim_bot.py


The script will launch a Chrome browser, navigate to the Aim Test, and begin clicking targets automatically for 30 seconds.


IMPORTANT NOTES
---------------
* Selector Accuracy: The bot's performance is entirely dependent on the accuracy of the TARGET_SELECTOR.
* Browser Cleanup: The line 'driver.quit()' is commented out by default, allowing you to view the final score. Uncomment the line if you prefer the browser to close automatically.
* Ethical Use: This script is for educational purposes to demonstrate web automation and Selenium techniques.

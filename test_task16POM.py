# test_population.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from page_object_module import task16homepage
from page_object_module.task16homepage import WorldPopulationPage


@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    driver.quit()


def test_live_population_count(driver):
    driver.get("https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live")
    page = WorldPopulationPage(driver)

    try:
        page.wait_for_population_visible()
        print("Live population count (press Ctrl+C to stop):")
        while True:
            population = page.get_population_count()
            print(population)
            time.sleep(1)  # adjust delay to control update frequency
    except KeyboardInterrupt:
        print("Stopped by user.")

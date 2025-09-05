# world_population_pom.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WorldPopulationPage:
    def __init__(self, driver):
        self.driver = driver
        self.population_xpath = '//div[@class="counter-ticker is-size-2-mobile"]'
    def wait_for_population_visible(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located((By.XPATH, self.population_xpath)))

    def get_population_count(self):
        element = self.driver.find_element(By.XPATH, self.population_xpath)
        return element.text

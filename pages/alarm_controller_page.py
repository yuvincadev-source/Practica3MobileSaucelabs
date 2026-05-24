from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AlarmControllerPage(BasePage):
    """Page Object de la pantalla Alarm Controller con Menu opciones."""

    _SELECTONE = (AppiumBy.ID, "io.appium.android.apis:id/one_shot")
    _SELECTSTAR= (AppiumBy.ID, "io.appium.android.apis:id/start_repeating")
    _SELECTSTOP = (AppiumBy.ID, "io.appium.android.apis:id/stop_repeating")

    def is_displayed(self) -> bool:
        """Verifica que la opcion menu alarm está visible."""
        return self.is_element_present(self._SELECTONE)
    
    def select_one_shot_alarm(self) -> "AlarmControllerPage":
        """Selecciona la opcion One Shot Alarm."""
        select = self.wait_for_element(self._SELECTONE)
        if not select.is_selected():
            select.click()
        return self

    """falta la segunda opcion  Start Repeating Alarm y tercera Stop Repeating Alarm """

    def go_back(self):
        """Vuelve un nivel y retorna AlarmPage."""
        from pages.alarm_page import AlarmPage
        self.driver.back()
        return AlarmPage(self.driver)




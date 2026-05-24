from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AlarmPage(BasePage):
    """Page Object del submenú Alarm."""

    _ALARM_CONTROLLER= (AppiumBy.ACCESSIBILITY_ID, "Alarm Controller")

    def is_displayed(self) -> bool:
        """Verifica que la pantalla Alarm está visible."""
        return self.is_element_present(self._ALARM_CONTROLLER)

    def go_to_alarm_controller(self):
        """Navega a Alarm Controller y retorna AlarmControllerPage."""
        from pages.alarm_controller_page import AlarmControllerPage
        self.wait_and_click(self._ALARM_CONTROLLER)
        return AlarmControllerPage(self.driver)
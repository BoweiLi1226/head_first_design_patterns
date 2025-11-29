# Observer Pattern Example Weather-O-Rama

from typing import Protocol, Set

class Subject(Protocol):
    def register_observer(self, observer: Observer) -> None: ...

    def remove_observer(self, observer: Observer) -> None: ...

    def notify_observers(self) -> None: ...

class WeatherData(Subject):
    def __init__(self):
        self.observers: Set[Observer] = set()
        self.temperature: float = 0.0
        self.humidity: float = 0.0
        self.pressure: float = 0.0

    def register_observer(self, observer: Observer) -> None:
        self.observers.add(observer)

    def remove_observer(self, observer: Observer) -> None:
        if observer in self.observers:
            self.observers.remove(observer)

    def notify_observers(self) -> None:
        for observer in self.observers:
            observer.update()

    def measurement_changed(self):
        self.notify_observers()

    # This is a test method so we can trigger the update, alternatively we can get data from web
    def set_measurements(self, temperature: float, humidity: float, pressure: float):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.measurement_changed()

    def get_temperature(self) -> float:
        return self.temperature

    def get_humidity(self) -> float:
        return self.humidity

    def get_pressure(self) -> float:
        return self.pressure

class Observer(Protocol):
    def update(self) -> None: ...

class DisplayElement(Protocol):
    def display(self) -> None: ...

class CurrentConditionsDisplay(Observer, DisplayElement):
    def __init__(self, weather_data: WeatherData):
        self.temperature: float = 0.0
        self.humidity: float = 0.0
        self.weather_data: WeatherData = weather_data
        self.weather_data.register_observer(self)

    def update(self) -> None:
        self.temperature = weather_data.get_temperature()
        self.humidity = weather_data.get_humidity()
        self.display()

    def display(self) -> None:
        print(f"Current Conditions: {self.temperature} F degrees and {self.humidity} % humidity")

class HeatIndexDisplay(Observer, DisplayElement):
    def __init__(self, weather_data: WeatherData):
        self.temperature: float = 0.0
        self.humidity: float = 0.0
        self.weather_data: WeatherData = weather_data
        self.weather_data.register_observer(self)

    def update(self) -> None:
        self.temperature = weather_data.get_temperature()
        self.humidity = weather_data.get_humidity()
        self.display()

    def display(self) -> None:
        heat_index = (self.temperature + self.humidity ** 2) / 3
        print(f"Heat Index: {heat_index}")

class ForcastDisplay(Observer, DisplayElement):
    def __init__(self, weather_data: WeatherData):
        self.current_pressure: float = 29.92
        self.last_pressure: float = 0.0
        self.weather_data: WeatherData = weather_data
        self.weather_data.register_observer(self)

    def update(self) -> None:
        self.last_pressure = self.current_pressure
        self.current_pressure = weather_data.get_pressure()
        self.display()

    def display(self) -> None:
        if self.last_pressure == self.current_pressure:
            print("Same")
        if self.last_pressure < self.current_pressure:
            print("Pressure Increased")
        else:
            print("Pressure Decreased")

if __name__ == '__main__':
    weather_data = WeatherData()
    current_conditions_display = CurrentConditionsDisplay(weather_data)
    heat_index_display = HeatIndexDisplay(weather_data)
    forcast_display = ForcastDisplay(weather_data)
    weather_data.set_measurements(65.0, 48.7, 30.0)
    weather_data.set_measurements(65.3, 48.4, 28.92)
    weather_data.set_measurements(65.2, 48.6, 29.32)

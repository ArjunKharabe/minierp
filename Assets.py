# assets_name, value,
# Hardware/ software
# condition / expiry date
from Employees import Entity

class Asset(Entity):
    def _init_(self, asset_id, name, value):
        self.__asset_id = asset_id
        self.__name = name
        self.__value = value

    @property
    def asset_id(self):
        return self.__asset_id

    @property
    def value(self):
        return self.__value

    def calculate_depreciation(self, years):
        current_val = self.__value * (0.9 ** years)
        return round(current_val, 2)

    def get_details(self):
        return f"Asset ID: {self._asset_id} | Name: {self.name} | Value: {self._value}"


    def _add_(self, other):
        return self._value + other._value

class Hardware(Asset):
    def _init_(self, asset_id, …
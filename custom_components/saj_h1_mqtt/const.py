"""Constants for the SAJ H1 MQTT integration."""

from __future__ import annotations

from datetime import timedelta
from enum import Enum, StrEnum
import logging

DOMAIN = "saj_h1_mqtt"
BRAND = "SAJ"
MANUFACTURER = "SAJ Electric"
MODEL = "H1 series inverter"
MODEL_SHORT = "H1"

# Configuration constants
CONF_SERIAL_NUMBER = "serial_number"
CONF_SCAN_INTERVAL_REALTIME_DATA = "scan_interval_realtime_data"
CONF_SCAN_INTERVAL_INVERTER_DATA = "scan_interval_inverter_data"
CONF_SCAN_INTERVAL_BATTERY_DATA = "scan_interval_battery_data"
CONF_SCAN_INTERVAL_BATTERY_CONTROLLER_DATA = "scan_interval_battery_controller_data"
CONF_SCAN_INTERVAL_CONFIG_DATA = "scan_interval_config_data"
CONF_ENABLE_SERIAL_NUMBER_PREFIX = "enable_serial_number_prefix"
CONF_ENABLE_ACCURATE_REALTIME_POWER_DATA = "enable_accurate_realtime_power_data"
CONF_ENABLE_MODBUS_DEBUG = "enable_modbus_debug"
CONF_ENABLE_MQTT_DEBUG = "enable_mqtt_debug"
CONF_PROTOCOL = "protocol"
CONF_MODBUS_HOST = "modbus_host"
CONF_MODBUS_PORT = "modbus_port"
CONF_MODBUS_DELAY = "modbus_delay"
CONF_MODBUS_WAIT = "modbus_wait"

# Service constants
SERVICE_READ_REGISTER = "read_register"
SERVICE_READ_REGISTERS = "read_registers"
SERVICE_WRITE_REGISTER = "write_register"
SERVICE_REFRESH_INVERTER_DATA = "refresh_inverter_data"
SERVICE_REFRESH_BATTERY_DATA = "refresh_battery_data"
SERVICE_REFRESH_BATTERY_CONTROLLER_DATA = "refresh_battery_controller_data"
SERVICE_REFRESH_CONFIG_DATA = "refresh_config_data"
SERVICE_SYNC_INVERTER_TIME = "sync_inverter_time"

# Coordinator constants
COORDINATOR_REALTIME_DATA = "realtime_data"
COORDINATOR_INVERTER_DATA = "inverter_data"
COORDINATOR_BATTERY_DATA = "battery_data"
COORDINATOR_BATTERY_CONTROLLER_DATA = "battery_controller_data"
COORDINATOR_CONFIG_DATA = "config_data"
COORDINATOR_OPERATIONAL_CONFIG_DATA = "operational_config_data"

# Attribute constants
ATTR_CONFIG_ENTRY = "config_entry"
ATTR_REGISTER = "register"
ATTR_REGISTER_FORMAT = "register_format"
ATTR_REGISTER_SIZE = "register_size"
ATTR_REGISTER_VALUE = "register_value"
ATTR_APP_MODE = "app_mode"

# Protocol constants
PROTOCOL_MQTT = "mqtt"
PROTOCOL_MODBUS = "modbus"

# Modbus constants
MODBUS_MAX_ATTEMPTS = 2
MODBUS_RETRY_DELAY = 0.05  # time in seconds
MODBUS_TIMEOUT = 5  # time in seconds
MODBUS_DATA_TRANSMISSION_TIMEOUT = 10  # time in seconds
MODBUS_MAX_REGISTERS = 0x64  # absolute max is 123 (0x7b) registers (over mqtt), 125 (0x7d) registers (over modbus) per query
MODBUS_DEVICE_ADDRESS = 0x01
MODBUS_READ_REQUEST = 0x03
MODBUS_WRITE_REQUEST = 0x06
MODBUS_WRITE_MULTIPLE_REQUEST = 0x10
MODBUS_ERROR_OFFSET = 0x80
MODBUS_READ_ERROR = MODBUS_READ_REQUEST + MODBUS_ERROR_OFFSET
MODBUS_WRITE_ERROR = MODBUS_WRITE_REQUEST + MODBUS_ERROR_OFFSET
MODBUS_WRITE_MULTIPLE_ERROR = MODBUS_WRITE_MULTIPLE_REQUEST + MODBUS_ERROR_OFFSET

# Modbus registers
MODBUS_REG_APP_MODE = 0x3247
MODBUS_REG_GRID_CHARGE_POWER_LIMIT = 0x3248
MODBUS_REG_GRID_FEED_POWER_LIMIT = 0x3249
MODBUS_REG_BATTERY_SOC_BACKUP = 0x3271
MODBUS_REG_BATTERY_SOC_HIGH = 0x3273
MODBUS_REG_BATTERY_SOC_LOW = 0x3274
MODBUS_REG_PASSIVE_MODE = 0x3636
MODBUS_REG_PASSIVE_GRID_CHARGE_POWER = 0x3637
MODBUS_REG_PASSIVE_GRID_DISCHARGE_POWER = 0x3638
MODBUS_REG_INVERTER_TIME_READ = 0x4000
MODBUS_REG_INVERTER_TIME_WRITE = 0x8020

# Mqtt constants
MQTT_READY = "MQTT_READY"
MQTT_QOS = 2
MQTT_RETAIN = False
MQTT_ENCODING = None
MQTT_DATA_TRANSMISSION = "data_transmission"
MQTT_DATA_TRANSMISSION_RSP = "data_transmission_rsp"
MQTT_DATA_TRANSMISSION_TIMEOUT = 10  # time in seconds
MQTT_WAIT_SLEEP_TIME = 0.05  # time in seconds

# Default constants
DEFAULT_MODBUS_PORT = 502
DEFAULT_SCAN_INTERVAL = timedelta(seconds=60)

LOGGER = logging.getLogger(__package__)


class WorkingMode(Enum):
    """Working mode."""

    INIT = 0
    WAIT = 1
    NORMAL = 2  # on grid run mode
    OFF_GRID = 3  # off grid run mode
    ON_GRID_LOAD = 4  # on grid load mode (disable battery, all extra power from grid)
    FAULT = 5
    UPDATE = 6
    TEST = 7
    SELF_CHECK = 8
    RESET = 9


class AppMode(Enum):
    """App mode."""

    SELF_USE = 0
    TIME_OF_USE = 1
    BACKUP = 2
    PASSIVE = 3


class PassiveMode(Enum):
    """Passive mode.

    REMARK: values for CHARGE and DISCHARGE are swapped
    compared to the values in the SAJ H1 inverter documentation.
    """

    STANDBY = 0
    DISCHARGE = 1
    CHARGE = 2


class PVState(StrEnum):
    """PV state."""

    PRODUCING = "producing"
    STANDBY = "standby"


class BatteryState(StrEnum):
    "Battery state."

    CHARGING = "charging"
    DISCHARGING = "discharging"
    STANDBY = "standby"


class GridState(StrEnum):
    """Grid state."""

    IMPORTING = "importing"
    EXPORTING = "exporting"
    STANDBY = "standby"


class SystemLoadState(StrEnum):
    "System load state."

    CONSUMING = "consuming"
    STANDBY = "standby"

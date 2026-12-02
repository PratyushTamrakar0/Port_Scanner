"""Menu interface."""
import sys

from .scanner import scan_single_port, scan_multiple_ports, scan_common_ports
from .utils import validate_ip, parse_port_list
import qlib
import logging
from qlib.log import get_module_logger, set_global_logger_level
qlib.init()

tmp_logger_01 = get_module_logger("tmp_logger_01", level=logging.INFO)
tmp_logger_01.info("1. tmp_logger_01 info show")

global_level = logging.WARNING + 1
set_global_logger_level(global_level)
tmp_logger_02 = get_module_logger("tmp_logger_02", level=logging.INFO)
tmp_logger_02.log(msg="2. tmp_logger_02 log show", level=global_level)
tmp_logger_02.info("3. tmp_logger_01 info do not show")
tmp_logger_01.info("3. tmp_logger_01 info do not show")
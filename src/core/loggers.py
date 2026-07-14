import logging.config
import os

import yaml
from src.config import settings

__all__ = ("set_logging",)


if not os.path.exists(settings.logs_dir):
    os.makedirs(settings.logs_dir)


def set_logging() -> None:
    """
    Модель настройки логирования.
    """

    files = [".logging.dev.yaml", ".logging.yaml"]
    for file in files:
        ls_file = os.path.join(settings.base_dir, file)
        if os.path.exists(ls_file):
            with open(ls_file, "rt", encoding="utf-8") as f:
                config = yaml.safe_load(f.read())
                logging.config.dictConfig(config)
            break
    else:
        print(f"Отсутствуют конфигурационные файлы: {', '.join(files)}")
        exit(0)

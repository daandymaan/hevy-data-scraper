import logging
class HevyLogger:
    _logger = None

    @staticmethod
    def get_logger():
        if HevyLogger._logger is None:
            HevyLogger._logger = logging.getLogger("HevyLogger")
            HevyLogger._logger.setLevel(logging.DEBUG)

            # file_handler = logging.FileHandler("hevy.log")
            # file_handler.setLevel(logging.DEBUG)

            stream_handler = logging.StreamHandler()
            stream_handler.setLevel(logging.DEBUG)

            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            stream_handler.setFormatter(formatter)

            # HevyLogger._logger.addHandler(file_handler)
            HevyLogger._logger.addHandler(stream_handler)
        
        return HevyLogger._logger
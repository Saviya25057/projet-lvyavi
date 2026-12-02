
import logging

class DatabaseErrorHandler(logging.Handler):

    def emit(self, record):
        try:
            from .models import ErrorLog

            message = record.getMessage()

            traceback_text = ""
            if record.exc_info:
                formatter = logging.Formatter()
                traceback_text = formatter.formatException(
                    record.exc_info
                )

            level = record.levelname
            if level not in ["INFO", "WARNING", "ERROR", "CRITICAL"]:
                level = "ERROR"

            ErrorLog.objects.create(
                title=message[:200],
                level=level,
                message=message,
                source=f"{record.pathname}:{record.lineno}"[:255],
                traceback=traceback_text
            )

        except Exception:
            self.handleError(record)

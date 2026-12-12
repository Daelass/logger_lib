from my_logger.levels import LogLevel
from my_logger.logger import Logger
from my_logger.handlers import ConsoleHandler, FileHandler
from my_logger.formatters import TextFormatter, JsonFormatter

# 1. Orkestratörü oluştur
app_logger = Logger(name="AuthService", level=LogLevel.DEBUG)

# 2. Konsol düğümünü bağla (Tüm logları düz metin gösterir)
console_node = ConsoleHandler(level=LogLevel.DEBUG, formatter=TextFormatter())
app_logger.add_handler(console_node)

# 3. Dosya düğümünü bağla (Sadece WARNING ve üstünü JSON olarak kaydeder)
file_node = FileHandler(filepath="errors.json", level=LogLevel.WARNING, formatter=JsonFormatter())
app_logger.add_handler(file_node)

# 4. Çalıştırır
app_logger.info("Servis başlatıldı.") # Sadece konsola gider.
app_logger.error("Veritabanı bağlantısı koptu!", retry_count=3, db_host="10.0.0.5") # Hem konsola hem JSON dosyasına gider

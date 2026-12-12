# MyLogger — Katmanlı ve Nesne Yönelimli Python Log Kütüphanesi

[English Version Below](#mylogger--layered-and-object-oriented-python-logging-library)

---

## 🇹🇷 Türkçe Dokümantasyon

**MyLogger**, Python ile sıfırdan geliştirilmiş; **Tek Sorumluluk Prensibi (Single Responsibility Principle)** ve **Katmanlı Mimari (Layered Architecture)** esaslarına dayanan, genişletilebilir ve iş parçacığı güvenli (thread-safe) bir günlükleme (logging) kütüphanesidir.

### Temel Özellikler

* **Katmanlı Node Mimarisi:** Her bileşen (Seviye, Kayıt, Biçimlendirici, Hedef ve Orkestratör) yalnızca kendi görevinden sorumludur.
* **Çoklu Hedef (Multi-Sink) Desteği:** Aynı anda hem konsola düz metin hem de dosyaya JSON formatında çıktı verebilir.
* **Seviye Bazlı Filtreleme:** `DEBUG`, `INFO`, `WARNING`, `ERROR` ve `CRITICAL` seviyeleri ile hem genel hem de hedef (handler) bazlı filtreleme sunar.
* **Yapılandırılmış Loglama (Structured Logging):** Ek anahtar-değer (`**extra`) parametrelerini destekleyen yerleşik `JsonFormatter` içerir.
* **Thread-Safety (İş Parçacığı Güvenliği):** `threading.Lock` mekanizması sayesinde eşzamanlı (multi-threaded) ortamlarda log satırlarının birbirine karışmasını önler.
* **Fail-Safe (Hata Toleransı):** Disk veya G/Ç (I/O) kaynaklı hatalarda ana uygulamanın çökmesini engeller, hataları dahili olarak yönetir.

---

### Mimari ve Klasör Yapısı

Her düğüm (node) kendi modülünde izole edilmiştir:

```text
proje_klasoru/
├── my_logger/
│   ├── __init__.py       # Facade: Dış dünyaya açılan temiz arayüz
│   ├── levels.py         # Seviye Katmanı: Log seviyeleri ve ağırlıkları (IntEnum)
│   ├── record.py         # Veri Modeli Katmanı: Değiştirilemez (immutable) LogRecord paketi
│   ├── formatters.py     # Biçimlendirme Katmanı: TextFormatter ve JsonFormatter
│   ├── handlers.py       # Hedef (Sink) Katmanı: ConsoleHandler ve FileHandler
│   └── logger.py         # Orkestratör Katman: Kayıt üretimi ve dağıtım yönetimi
├── tests/
│   └── test_logger.py    # Otomatik birim testleri (unittest)
└── main.py               # Örnek kullanım senaryosu
```

---

### Kurulum ve Kullanım

Kütüphane harici bir bağımlılık gerektirmez; yalnızca Python standart kütüphanelerini (`abc`, `dataclasses`, `datetime`, `enum`, `json`, `sys`, `threading`) kullanır. `my_logger` klasörünü projenizin kök dizinine kopyalamanız yeterlidir.

#### Örnek Kullanım (`main.py`)

```python
from my_logger import (
    Logger,
    LogLevel,
    ConsoleHandler,
    FileHandler,
    TextFormatter,
    JsonFormatter,
)

# 1. Orkestratörü (Logger) oluşturun
logger = Logger(name="AuthService", level=LogLevel.DEBUG)

# 2. Konsol düğümünü bağlayın (Tüm logları düz metin olarak gösterir)
console_handler = ConsoleHandler(
    level=LogLevel.DEBUG,
    formatter=TextFormatter()
)
logger.add_handler(console_handler)

# 3. Dosya düğümünü bağlayın (Sadece WARNING ve üstünü JSON olarak kaydeder)
file_handler = FileHandler(
    filepath="app_errors.json",
    level=LogLevel.WARNING,
    formatter=JsonFormatter()
)
logger.add_handler(file_handler)

# 4. Log kayıtları oluşturun
logger.debug("Konfigürasyon dosyası okundu.")
logger.info("Kullanıcı oturum açma isteği alındı.")
logger.warning("Bellek kullanımı %85 seviyesine ulaştı.", memory_mb=870)
logger.error("Veritabanı bağlantısı zaman aşımına uğradı!", db_host="10.0.0.12", retry=3)
```

---

### Testlerin Çalıştırılması

Projede yer alan birim testlerini çalıştırmak için terminalde proje kök dizinindeyken şu komutu kullanabilirsiniz:

```bash
python3 -m unittest discover -s tests
```

---

### Genişletilebilirlik (Yeni Düğüm Ekleme)

Yeni bir hedef (örneğin HTTP Webhook veya Veritabanı) eklemek için `BaseHandler` sınıfından türetme yapmanız yeterlidir:

```python
from my_logger import BaseHandler

class CustomWebhookHandler(BaseHandler):
    def emit(self, formatted_message: str) -> None:
        # Biçimlendirilmiş mesajı ilgili API'ye gönderme mantığı
        pass
```

---

---

## 🇬🇧 English Documentation

**MyLogger** is an extensible, thread-safe logging library built from scratch in Python, strictly adhering to the **Single Responsibility Principle (SRP)** and **Layered Architecture** patterns.

### Key Features

* **Layered Node Architecture:** Every component (Level, Record, Formatter, Handler, and Orchestrator) is isolated and responsible for a single task.
* **Multi-Sink Support:** Route logs simultaneously to multiple outputs (e.g., plain text to the console and JSON to a file).
* **Granular Level Filtering:** Supports `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL` levels at both the global logger level and individual handler levels.
* **Structured Logging:** Built-in `JsonFormatter` supporting arbitrary contextual key-value pairs (`**extra`).
* **Thread-Safety:** Uses `threading.Lock` during write operations to prevent interleaved log lines in multi-threaded applications.
* **Fail-Safe Execution:** Internal I/O errors are caught and handled gracefully so that logging failures never crash the host application.

---

### Architecture & Directory Structure

Each architectural node resides in its own dedicated module:

```text
project_root/
├── my_logger/
│   ├── __init__.py       # Facade: Clean public API entry point
│   ├── levels.py         # Level Layer: Log severity definitions (IntEnum)
│   ├── record.py         # Data Model Layer: Immutable LogRecord payload
│   ├── formatters.py     # Formatting Layer: TextFormatter and JsonFormatter
│   ├── handlers.py       # Sink Layer: ConsoleHandler and FileHandler
│   └── logger.py         # Orchestrator Layer: Record creation and dispatching
├── tests/
│   └── test_logger.py    # Automated unit tests (unittest)
└── main.py               # Example usage script
```

---

### Installation & Quick Start

This library has **zero external dependencies** and relies solely on the Python Standard Library (`abc`, `dataclasses`, `datetime`, `enum`, `json`, `sys`, `threading`). Simply place the `my_logger` package inside your project root.

#### Usage Example (`main.py`)

```python
from my_logger import (
    Logger,
    LogLevel,
    ConsoleHandler,
    FileHandler,
    TextFormatter,
    JsonFormatter,
)

# 1. Initialize the Logger orchestrator
logger = Logger(name="AuthService", level=LogLevel.DEBUG)

# 2. Attach a Console node (Outputs all logs as plain text)
console_handler = ConsoleHandler(
    level=LogLevel.DEBUG,
    formatter=TextFormatter()
)
logger.add_handler(console_handler)

# 3. Attach a File node (Persists WARNING and above as JSON)
file_handler = FileHandler(
    filepath="app_errors.json",
    level=LogLevel.WARNING,
    formatter=JsonFormatter()
)
logger.add_handler(file_handler)

# 4. Emit log events
logger.debug("Configuration file loaded.")
logger.info("User login request received.")
logger.warning("Memory usage reached 85%.", memory_mb=870)
logger.error("Database connection timed out!", db_host="10.0.0.12", retry=3)
```

---

### Running Tests

To execute the unit test suite from the project root directory, run:

```bash
python3 -m unittest discover -s tests
```

---

### Extensibility (Adding Custom Nodes)

To add a new output target (such as an HTTP Webhook or a Database sink), subclass `BaseHandler` and implement the `emit` method:

```python
from my_logger import BaseHandler

class CustomWebhookHandler(BaseHandler):
    def emit(self, formatted_message: str) -> None:
        # Logic to dispatch the formatted log message to an external API
        pass
```
# 🖥️ Hostname Tool

Простой CLI-инструмент для смены hostname в Linux-системах 
<!-- с поддержкой:

* случайного выбора имени
* ручной установки
* автоматических бэкапов
* логирования

---

## 🚀 Возможности

* 🔀 Случайный hostname из файла
* ✏️ Установка своего hostname
* 💾 Автоматический бэкап `/etc/hostname` и `/etc/hosts`
* 📜 Логирование изменений
* ⚡ Быстрое применение без перезагрузки
* 🧠 Проверка валидности имени

---

## 📦 Установка

```bash
git clone https://github.com/your-username/hostname-tool.git
cd hostname-tool
chmod +x hostname_tool.py
```

---

## 📄 Файл с именами

Создай файл:

```bash
hostsname.txt
```

Пример содержимого:

```
server-01
node-02
alpha
beta-host
test-machine
```

---

## ⚙️ Использование

### 🔀 Случайный hostname

```bash
sudo ./hostname_tool.py --random
```

---

### ✏️ Установить вручную

```bash
sudo ./hostname_tool.py --set my-server
```

---

## 🧾 Пример вывода

```
Backup: /root/hostname_backup_1710000000
Current hostname: my-server
To refresh shell run: exec bash
```

---

## 🏷️ Версии

| Версия | Описание                                 |
| ------ | ---------------------------------------- |
| v2.0   | Базовый функционал (set/random)          |
| v2.1   | Добавлены бэкапы и логирование           |
| v2.2   | Проверка применения + обновление консоли |

---

## 📁 Структура проекта

```
hostname-tool/
├── hostname_tool.py
├── hostsname.txt
└── README.md
```

---

## ⚠️ Требования

* Linux (Debian / Ubuntu / Arch и т.д.)
* Python 3
* root-права (sudo)

---

## 🔒 Безопасность

Инструмент:

* изменяет системные файлы
* требует root-доступ

Перед применением автоматически создаётся бэкап.

---

## 📜 Логи

```
/var/log/hostname_tool.log
```

---

## 💡 Обновление консоли

После смены hostname выполни:

```bash
exec bash
```

---

## 🛠️ Roadmap

* [ ] Генерация hostname (random hash)
* [ ] Привязка к MAC-адресу
* [ ] systemd автозапуск
* [ ] Web UI (FastAPI)

---

## 🤝 Контрибьютинг

Pull requests приветствуются.

---

## 📄 Лицензия

MIT

---

## ☕ Поддержка

Если проект полезен — можешь поддержать разработку 😉

---

-->

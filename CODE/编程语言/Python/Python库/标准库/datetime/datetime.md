## ✅ 一、什么是 Python 的 `datetime` 标准库？

Python 提供了一个内置的标准库模块，叫做 `datetime`（全小写模块名，但注意：实际导入时是 `datetime.datetime` 等类），它用于：

> 处理日期（date）、时间（time）、日期时间（datetime）、时间间隔（timedelta）等与时间相关的操作。

它是 Python 标准库的一部分，无需安装第三方包，直接 `import datetime` 即可使用。

---

## ✅ 二、datetime 模块的核心类（你最常使用的）

在 `datetime` 模块中，有几个非常重要的类，你经常会用到：

| 类                                 | 说明                                                         | 用途举例                 |
| ---------------------------------- | ------------------------------------------------------------ | ------------------------ |
| `datetime.date`                    | 表示日期（年、月、日），不含时间                             | 比如 2024-06-01          |
| `datetime.time`                    | 表示时间（时、分、秒、微秒），不含日期                       | 比如 14:30:00            |
| `datetime.datetime`                | 表示 日期 + 时间（最常用）                                   | 比如 2024-06-01 14:30:00 |
| `datetime.timedelta`               | 表示 时间间隔 / 持续时间（比如 3 天、2 小时）                | 用于日期计算，如加减天数 |
| `datetime.tzinfo`（和 `timezone`） | 用于处理 时区（高级用法，通常用第三方库如 `pytz` 或 Python 3.9+ 的 `zoneinfo` 更方便） | 时区相关，比如 UTC+8     |

> ⚠️ 注意：这些类是 `datetime` 模块下的类，所以导入和使用时要特别注意命名空间。

---

## ✅ 三、最常用的类：`datetime.datetime`

这是最常用的类，用于表示 日期和时间，比如：

```python
2024-06-01 15:30:45
```

### ✅ 1. 导入方式

```python
import datetime

# 使用 datetime 模块中的 datetime 类
now = datetime.datetime.now()
```

或者为了简化书写，很多人会这样导入：

```python
from datetime import datetime

now = datetime.now()  # 更简洁
```

---

### ✅ 2. 常见用法和功能

#### ✅ (1) 获取当前日期和时间

```python
from datetime import datetime

# 获取当前日期和时间（本地时区）
now = datetime.now()
print(now)  # 输出类似：2024-06-01 14:35:22.123456
```

🔍 返回的是一个 `datetime` 对象，包含：
• 年、月、日

• 时、分、秒

• 微秒（精确到百万分之一秒）

• 时区信息（默认通常是 None，即无时区）


---

#### ✅ (2) 创建一个指定的日期时间对象

```python
from datetime import datetime

# 手动创建一个 datetime 对象
dt = datetime(2024, 6, 1, 14, 30, 0)  # 年, 月, 日, 时, 分, 秒
print(dt)  # 输出：2024-06-01 14:30:00
```

🔒 注意：
• 月份、日期、小时等都是 整数

• 没有 0 开头的月份或日期！ 即 1 月就是 `1`，不是 `01`

• 如果你提供的是字符串，比如 `'20240601'`，你需要先用 `strptime` 解析！


---

#### ✅ (3) 将字符串解析为 datetime 对象（重要！）

这是你之前问题中用到的方法：

```python
from datetime import datetime

date_str = "20240601"           # 格式：YYYYMMDD
dt = datetime.strptime(date_str, '%Y%m%d')  # 解析字符串为 datetime 对象
print(dt)  # 输出：2024-06-01 00:00:00
```

🔍 `strptime` = string parse time

• 第一个参数：日期时间字符串，比如 `"20240601"` 或 `"2024-06-01 14:30:00"`

• 第二个参数：格式字符串（format），告诉 Python 字符串的格式，比如：

  • `'%Y%m%d'` → `'20240601'`

  • `'%Y-%m-%d'` → `'2024-06-01'`

  • `'%Y.%m.%d'` → `'2024.06.01'`

  • `'%Y-%m-%d %H:%M:%S'` → `'2024-06-01 14:30:00'`


🔧 常用格式说明：

| 格式符 | 含义                     | 示例   |
| ------ | ------------------------ | ------ |
| `%Y`   | 4 位年份                 | 2024   |
| `%m`   | 2 位月份（01-12）        | 06     |
| `%d`   | 2 位日期（01-31）        | 01     |
| `%H`   | 24 小时制的小时（00-23） | 14     |
| `%M`   | 分钟（00-59）            | 30     |
| `%S`   | 秒（00-59）              | 45     |
| `%f`   | 微秒（000000-999999）    | 123456 |

---

#### ✅ (4) 将 datetime 对象格式化为字符串（`strftime`）

这是 `strptime` 的反操作，用于 把 datetime 对象格式化成字符串，比如用于显示、保存等。

```python
from datetime import datetime

dt = datetime(2024, 6, 1, 14, 30)
formatted = dt.strftime('%Y-%m-%d %H:%M:%S')
print(formatted)  # 输出：2024-06-01 14:30:00
```

🔧 常用格式同上（`strftime` 和 `strptime` 的格式符基本一致）

---

#### ✅ (5) 获取日期时间的各个部分

```python
from datetime import datetime

dt = datetime(2024, 6, 1, 14, 30, 45)

print(dt.year)   # 2024
print(dt.month)  # 6
print(dt.day)    # 1
print(dt.hour)   # 14
print(dt.minute) # 30
print(dt.second) # 45
```

---

#### ✅ (6) 日期时间运算（用 `timedelta`）

```python
from datetime import datetime, timedelta

dt = datetime(2024, 6, 1)
tomorrow = dt + timedelta(days=1)      # 加 1 天
last_week = dt - timedelta(days=7)     # 减 7 天
in_3_hours = dt + timedelta(hours=3)   # 加 3 小时

print("明天：", tomorrow)
print("一周前：", last_week)
print("3小时后：", in_3_hours)
```

🔒 `timedelta` 表示一段时间间隔，可用于对日期进行加减操作，支持：
• 天（days）

• 小时（hours）

• 分钟（minutes）

• 秒（seconds）

• 微秒（microseconds）


---

## ✅ 四、其他相关类（简要）

| 类                   | 说明                    | 简单用法                           |
| -------------------- | ----------------------- | ---------------------------------- |
| `datetime.date`      | 只包含年、月、日        | `d = datetime.date(2024, 6, 1)`    |
| `datetime.time`      | 只包含时、分、秒、微秒  | `t = datetime.time(14, 30, 0)`     |
| `datetime.timedelta` | 表示时间差，用于加减    | `delta = timedelta(days=1)`        |
| `datetime.timezone`  | 表示时区（Python 3.2+） | 一般用 `pytz` 或 `zoneinfo` 更方便 |

---

## ✅ 五、总结：`datetime` 标准库有什么用？

Python 的 `datetime` 标准库让你可以：

| 功能                       | 说明                                   |
| -------------------------- | -------------------------------------- |
| ✅ 获取当前时间             | `datetime.now()`                       |
| ✅ 创建指定日期/时间        | `datetime(2024, 6, 1, 14, 30)`         |
| ✅ 解析字符串为日期对象     | `strptime("20240601", "%Y%m%d")`       |
| ✅ 格式化日期为字符串       | `strftime("%Y-%m-%d")`                 |
| ✅ 获取年、月、日等字段     | `dt.year`, `dt.month`...               |
| ✅ 日期时间计算（加减）     | 用 `timedelta`，比如加 1 天、减 3 小时 |
| ✅ 处理日期和时间相关的逻辑 | 比如定时任务、数据过滤、时间差计算等   |

---

## ✅ 六、推荐导入方式（简化代码）

为了少写 `datetime.datetime`，通常这样导入：

```python
from datetime import datetime, timedelta, date

# 然后可以直接用：
now = datetime.now()
tomorrow = now + timedelta(days=1)
```

---

## ✅ 七、一句话总结

> Python 的标准库 `datetime` 提供了一组强大的类（如 `datetime`、`date`、`timedelta`），用于处理日期、时间、时间差、格式转换等操作，是处理时间相关逻辑的首选标准工具。


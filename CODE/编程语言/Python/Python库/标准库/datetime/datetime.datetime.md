Python 的 `datetime` 模块（注意：模块名是 `datetime`，不是 `datatime`）中有一个非常重要的类叫做 **`datetime` 类**（即 `datetime.datetime`），它用于表示**日期和时间**，包括年、月、日、时、分、秒和微秒。

------

## 一、导入 datetime 类

通常我们会这样导入：

```
from datetime import datetime
```

这样你就可以直接使用 `datetime` 类，而不需要每次都写 `datetime.datetime`。

------

## 二、datetime 类的基本功能

`datetime` 类可以用来表示一个具体的日期和时间，比如：2024年4月1日 15点30分45秒。

### 1. 获取当前日期和时间

```
from datetime import datetime

now = datetime.now()  # 获取当前的本地日期和时间
print(now)
# 输出示例：2024-04-01 15:30:45.123456
```

返回的是一个 `datetime` 对象，包含当前的年、月、日、时、分、秒和微秒。

------

### 2. 创建一个指定的 datetime 对象

你可以使用 `datetime(year, month, day, hour, minute, second, microsecond)` 来创建一个指定日期时间的对象：

```
dt = datetime(2024, 4, 1, 15, 30, 45)
print(dt)
# 输出：2024-04-01 15:30:45
```

参数说明：

| 参数        | 含义 | 范围/说明                    |
| ----------- | ---- | ---------------------------- |
| year        | 年   | 如 2024                      |
| month       | 月   | 1-12                         |
| day         | 日   | 1-31（根据月份和闰年等限制） |
| hour        | 时   | 0-23（默认为0）              |
| minute      | 分   | 0-59（默认为0）              |
| second      | 秒   | 0-59（默认为0）              |
| microsecond | 微秒 | 0-999999（默认为0）          |

> 注意：如果不提供时、分、秒等，默认为 0。

------

## 三、datetime 对象的常用属性和方法

一个 `datetime` 对象包含以下常用属性：

```
dt = datetime(2024, 4, 1, 15, 30, 45)

print(dt.year)    # 2024
print(dt.month)   # 4
print(dt.day)     # 1
print(dt.hour)    # 15
print(dt.minute)  # 30
print(dt.second)  # 45
print(dt.microsecond)  # 0
```

------

## 四、常用的方法

### 1. `strftime(format)` —— 格式化日期时间为字符串

将 `datetime` 对象按照指定的格式转换为字符串：

```
dt = datetime(2024, 4, 1, 15, 30)
formatted = dt.strftime("%Y-%m-%d %H:%M:%S")
print(formatted)
# 输出：2024-04-01 15:30:00
```

常见格式代码：

| 格式代码 | 说明                  | 示例   |
| -------- | --------------------- | ------ |
| `%Y`     | 四位年份              | 2024   |
| `%m`     | 两位月份（01-12）     | 04     |
| `%d`     | 两位日期（01-31）     | 01     |
| `%H`     | 24小时制小时（00-23） | 15     |
| `%M`     | 分钟（00-59）         | 30     |
| `%S`     | 秒（00-59）           | 45     |
| `%A`     | 星期全名              | Monday |
| `%a`     | 星期缩写              | Mon    |
| `%B`     | 月份全名              | April  |
| `%b`     | 月份缩写              | Apr    |

------

### 2. `strptime(string, format)` —— 字符串解析为 datetime 对象（类方法）

这是 `datetime` 类的一个**类方法**，用于将格式化的日期时间字符串转换为 `datetime` 对象。

```
date_string = "2024-04-01 15:30:45"
dt = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
print(dt)
# 输出：2024-04-01 15:30:45
```

------

### 3. 其他实用方法

- `today()`：获取今天的日期和时间（类方法，类似于 `now()` 但不含时区信息）

  ```
  today = datetime.today()
  print(today)
  ```

- `now(tz=None)`：获取当前日期和时间，可传入时区（需要 `pytz` 等第三方库支持时区）

- `replace(year, month, day, ...)`：替换 datetime 对象的某个字段，生成新的对象

  ```
  new_dt = dt.replace(year=2025)
  print(new_dt)  # 2025-04-01 15:30:45
  ```

------

## 五、总结

| 功能           | 方法/属性                           | 说明                                     |
| -------------- | ----------------------------------- | ---------------------------------------- |
| 获取当前时间   | `datetime.now()`                    | 返回当前本地日期时间                     |
| 创建指定时间   | `datetime(year, month, day, ...)`   | 构造一个特定日期时间对象                 |
| 获取字段值     | `.year`, `.month`, `.day`, ...      | 访问年、月、日等属性                     |
| 格式化为字符串 | `.strftime(format)`                 | 将 datetime 格式化为自定义字符串         |
| 从字符串解析   | `datetime.strptime(string, format)` | 将格式化字符串转为 datetime 对象         |
| 替换字段       | `.replace(...)`                     | 生成一个新的 datetime 对象，修改某些字段 |

------

## 六、完整示例

```
from datetime import datetime

# 获取当前时间
now = datetime.now()
print("当前时间:", now)

# 创建一个指定的 datetime
dt = datetime(2024, 12, 25, 8, 0, 0)
print("圣诞节早上8点:", dt)

# 获取各个部分
print("年:", dt.year)
print("月:", dt.month)
print("日:", dt.day)

# 格式化输出
formatted = dt.strftime("%Y年%m月%d日 %H时%M分")
print("格式化后:", formatted)

# 从字符串解析
date_str = "2023-01-01 12:00:00"
parsed_dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print("解析后的 datetime:", parsed_dt)
```

------

如果你有更具体的需求，比如时区处理、时间差计算（可用 `timedelta`）、或者与 `date` / `time` 类的关系，也可以继续问我！
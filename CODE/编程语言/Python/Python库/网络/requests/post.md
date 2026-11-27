# 📗 `requests.post()`详解

`requests.post()`是 `requests`库提供的用于发送 **HTTP POST 请求** 的方法，它是 Web 开发和 API 调用中最常用的方法之一，常用于：

- 提交表单数据
- 上传文件
- 发送 JSON 数据到 API
- 登录认证
- 提交用户输入等

相比 GET 请求（用于获取数据），POST 请求通常用于**向服务器提交数据**，这些数据可以放在请求体（body）中，而不是 URL 中。

------

## 一、基本语法

```
requests.post(url, data=None, json=None, headers=None, cookies=None, auth=None, timeout=None, allow_redirects=True, proxies=None, verify=None, files=None, stream=None, cert=None)
```

- **返回值**：返回一个 [`Response`](https://docs.python-requests.org/en/latest/api/#requests.Response)对象，包含服务器响应的所有信息。

------

## 二、核心参数详细介绍

下面是 `requests.post()`方法中**最常用和重要参数的详细说明**，包括它们的作用、传入方式、适用场景等。

------

### 1. `url`（必需）

- **说明**：目标资源的 URL，即你要发送 POST 请求的服务器地址。
- **类型**：`str`
- **必填**：✅ 是

```
url = 'https://httpbin.org/post'
```

------

### 2. `data`（表单数据 / Form Data）

- **说明**：用于发送 **表单格式的数据**（通常是 `application/x-www-form-urlencoded`或 `multipart/form-data`），数据以键值对（字典）形式传入。
- **类型**：`dict`、`bytes`、`file-like object`或可迭代对象
- **适用场景**：传统的 HTML 表单提交、登录等
- **示例**：

```
data = {
    'username': 'admin',
    'password': '123456'
}

response = requests.post('https://httpbin.org/post', data=data)
print(response.json())  # 查看服务器接收到的表单数据
```

- **注意**：`data`参数提交的数据，通常 Content-Type 是 `application/x-www-form-urlencoded`，但如果上传文件，则可能是 `multipart/form-data`。

------

### 3. `json`（发送 JSON 数据）

- **说明**：用于发送 **JSON 格式的数据**，requests 会自动将 Python 字典转换为 JSON 字符串，并设置请求头 `Content-Type: application/json`。
- **类型**：`dict`、`list`等可序列化为 JSON 的对象
- **适用场景**：现代 RESTful API，绝大多数情况下推荐使用！
- **示例**：

```
payload = {
    'name': 'Alice',
    'age': 25,
    'city': 'Beijing'
}

response = requests.post('https://httpbin.org/post', json=payload)
print(response.json())  # 服务器会原样返回你提交的 JSON 数据
```

- **优势**：比手动设置 `headers`和 `data`更简洁、更安全，推荐在调用 JSON API 时优先使用！

------

### 4. `headers`（请求头）

- **说明**：用于设置 HTTP 请求头，比如指定内容类型、授权信息、自定义字段等。
- **类型**：`dict`
- **常见用途**：
  - 指定 `Content-Type`
  - 传递 `Authorization`Token
  - 自定义请求标识等
- **示例**：

```
headers = {
    'User-Agent': 'MyApp/1.0',
    'Content-Type': 'application/json',
    'X-Requested-With': 'XMLHttpRequest'
}

response = requests.post('https://httpbin.org/headers', headers=headers, json={'key': 'value'})
print(response.json()['headers'])  # 查看服务器接收到的请求头
```

------

### 5. `headers`+ `data`自定义 Content-Type（高级用法）

如果你**不使用 `json=`参数**，而是自己构造 JSON 字符串并通过 `data=`发送，那么你需要手动设置：

```
import json

payload = {'name': 'Bob', 'age': 30}
headers = {'Content-Type': 'application/json'}

response = requests.post(
    'https://httpbin.org/post',
    data=json.dumps(payload),  # 手动转为 JSON 字符串
    headers=headers
)
```

> ✅ 但一般更推荐直接使用 `json=payload`，requests 会帮你搞定序列化和请求头。

------

### 6. `cookies`（发送 Cookies）

- **说明**：在请求中附带 Cookies，可以是字典或 `RequestsCookieJar`对象。
- **类型**：`dict`或 `RequestsCookieJar`
- **示例**：

```
cookies = {
    'session_id': 'abc123',
    'token': 'xyz'
}

response = requests.post('https://httpbin.org/cookies', cookies=cookies)
print(response.json())  # 查看服务器接收到的 Cookies
```

------

### 7. `auth`（HTTP 基本认证）

- **说明**：用于 HTTP Basic Auth，传入 `(username, password)`元组。
- **类型**：`tuple`
- **示例**：

```
response = requests.post(
    'https://httpbin.org/basic-auth/user/pass',
    auth=('user', 'pass')
)
print(response.status_code)  # 200 表示认证成功
```

------

### 8. `timeout`（超时时间）

- **说明**：设置请求超时时间（单位：秒），防止因服务器无响应导致程序卡死。
- **类型**：`float`或 `tuple`如 `(连接超时, 读取超时)`
- **示例**：

```
response = requests.post('https://httpbin.org/delay/10', json={'key': 'value'}, timeout=5)
```

------

### 9. `files`（上传文件）

- **说明**：用于上传文件，比如上传图片、文档等。传入一个字典，键是表单字段名，值可以是文件对象或 `(文件名, 文件对象, MIME类型)`元组。
- **类型**：`dict`
- **示例**：

```
files = {
    'file': ('report.pdf', open('report.pdf', 'rb'), 'application/pdf')
}

response = requests.post('https://httpbin.org/post', files=files)
print(response.json())  # 服务器返回你上传的文件信息
```

- **多文件上传**：

```
files = [
    ('images', ('image1.jpg', open('image1.jpg', 'rb'), 'image/jpeg')),
    ('images', ('image2.jpg', open('image2.jpg', 'rb'), 'image/jpeg'))
]
```

- **注意**：记得在完成后关闭文件，或者使用 `with`语句。

------

### 10. `allow_redirects`（是否允许重定向）

- **说明**：是否自动跟随 HTTP 重定向（状态码 3xx），默认为 `True`。
- **类型**：`bool`
- **示例**：

```
response = requests.post('https://httpbin.org/redirect/1', allow_redirects=False)
print(response.status_code)  # 302
```

------

### 11. `proxies`（代理设置）

- **说明**：设置 HTTP / HTTPS 代理，用于访问受限资源、隐藏 IP 等。
- **类型**：`dict`
- **示例**：

```
proxies = {
    'http': 'http://127.0.0.1:8080',
    'https': 'http://127.0.0.1:8080'
}

response = requests.post('https://httpbin.org/post', json={'key': 'value'}, proxies=proxies)
```

------

### 12. `verify`（SSL 证书验证）

- **说明**：是否验证 HTTPS 请求的 SSL 证书，默认为 `True`。可设为 `False`（不推荐）或指定证书路径。
- **类型**：`bool`或 `str`
- **示例**：

```
# 不验证 SSL（仅测试用！）
response = requests.post('https://expired.badssl.com/', verify=False)
```

或使用自定义证书：

```
response = requests.post('https://example.com', verify='/path/to/cert.pem')
```

------

### 13. `stream`（流式响应）

- **说明**：是否以流方式处理响应内容，常用于下载大文件时避免占用过多内存。
- **类型**：`bool`
- **示例**：

```
response = requests.post('https://example.com/download', stream=True)
```

------

### 14. `cert`（客户端证书）

- **说明**：用于双向 TLS/SSL 客户端认证，传入证书路径或 (cert, key) 元组。
- **类型**：`str`或 `tuple`
- **示例**：

```
response = requests.post('https://example.com', cert=('/path/client.crt', '/path/client.key'))
```

------

## 三、Response 对象常用属性与方法

调用 `requests.post()`后返回的是一个 `Response`对象，常用属性/方法如下：

| 属性/方法                     | 说明                                                 |
| ----------------------------- | ---------------------------------------------------- |
| `response.status_code`        | HTTP 响应状态码，如 200、400、500 等                 |
| `response.text`               | 响应内容（字符串，适合文本、HTML、JSON）             |
| `response.content`            | 响应内容（二进制，适合图片、文件）                   |
| `response.json()`             | 将 JSON 格式内容解析为 Python 对象（推荐）           |
| `response.headers`            | 响应头（字典格式）                                   |
| `response.url`                | 最终请求的 URL（含重定向后的地址）                   |
| `response.encoding`           | 响应编码，可手动设置如 `response.encoding = 'utf-8'` |
| `response.raise_for_status()` | 若状态码非 2xx，抛出异常，用于判断请求是否成功       |

------

## 四、完整示例代码

### 示例 1：发送 JSON 数据（推荐 👍）

```
import requests

url = 'https://httpbin.org/post'
payload = {
    'name': 'Tom',
    'age': 28,
    'city': 'Shanghai'
}

headers = {'User-Agent': 'MyApp/1.0'}

response = requests.post(url, json=payload, headers=headers)
print('状态码:', response.status_code)
print('响应 JSON:', response.json())
```

------

### 示例 2：发送表单数据

```
data = {
    'user': 'admin',
    'pwd': '123456'
}

response = requests.post('https://httpbin.org/post', data=data)
print(response.json())
```

------

### 示例 3：上传文件

```
files = {'file': open('example.txt', 'rb')}
response = requests.post('https://httpbin.org/post', files=files)
print(response.json())
```

------

## 五、总结：requests.post() 常用参数一览表

| 参数名            | 说明                                      | 类型             | 是否常用 |
| ----------------- | ----------------------------------------- | ---------------- | -------- |
| `url`             | 请求的目标地址                            | `str`            | ✅ 必填   |
| `data`            | 发送表单格式数据（x-www-form-urlencoded） | `dict`等         | ✅ 常用   |
| `json`            | 发送 JSON 格式数据（推荐用于现代 API）    | `dict`/ `list`   | ✅ 推荐   |
| `headers`         | 自定义请求头                              | `dict`           | ✅ 常用   |
| `cookies`         | 发送 Cookies                              | `dict`等         | ⚠️ 按需   |
| `auth`            | HTTP 基本认证                             | `(user, pwd)`    | ⚠️ 按需   |
| `timeout`         | 请求超时时间                              | `float`/ `tuple` | ✅ 推荐   |
| `files`           | 上传文件                                  | `dict`           | ⚠️ 按需   |
| `allow_redirects` | 是否允许重定向                            | `bool`           | ⚠️ 按需   |
| `proxies`         | 设置代理                                  | `dict`           | ⚠️ 按需   |
| `verify`          | 是否验证 SSL 证书                         | `bool`/ `str`    | ⚠️ 按需   |
| `stream`          | 是否流式处理响应                          | `bool`           | ⚠️ 按需   |
| `cert`            | 客户端证书                                | `str`/ `tuple`   | ⚠️ 按需   |

------

## ✅ 最佳实践建议

- **推荐优先使用 `json=`参数** 来发送结构化数据，尤其调用 RESTful API 时。
- **总是设置 `timeout`**，避免程序因网络问题卡死。
- **检查 `response.status_code`或使用 `raise_for_status()`** 判断请求是否成功。
- **使用 try-except 捕获异常**，增强代码健壮性。
- **上传文件或敏感数据时注意安全和资源释放**（比如及时关闭文件句柄）。

------

🔧 **如果你有具体的 POST 使用场景，比如：**

- 调用某个登录 API
- 提交一个表单
- 上传图片到服务器
- 给第三方平台发 JSON 数据

欢迎告诉我，我可以为你提供**针对性更强、可直接运行的代码示例！**
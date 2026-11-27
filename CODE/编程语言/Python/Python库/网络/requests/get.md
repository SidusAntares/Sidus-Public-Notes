- 当然！下面是对 Python 中 `requests.get()`方法的**更加详细、全面的介绍**，不仅包括基本用法，还会深入讲解每一个常用参数的**含义、作用及如何传入**，帮助你全面掌握如何使用 `requests.get()`发送 HTTP GET 请求。

  ------

  # 📘 `requests.get()`详解

  `requests.get()`是 `requests`库提供的一个函数，用于向指定的 URL 发送 **HTTP GET 请求**，是访问网页、调用 API 最常用的方法之一。

  ------

  ## 一、基本语法

  ```
  requests.get(url, params=None, headers=None, cookies=None, auth=None, timeout=None, allow_redirects=True, proxies=None, verify=None, stream=None, cert=None)
  ```

  - **返回值**：返回一个 [`Response`](https://docs.python-requests.org/en/latest/api/#requests.Response)对象，包含服务器返回的所有信息，如状态码、响应头、内容等。

  ------

  ## 二、参数详细介绍

  下面是 `requests.get()`方法中常用和重要的参数说明，包括它们的**含义、传入方式、常见用途**。

  ------

  ### 1. `url`（必需）

  - **说明**：目标资源的 URL 地址，是你想要请求的服务器地址。
  - **类型**：`str`
  - **必填**：✅ 是
  - **示例**：

  ```
  url = 'https://httpbin.org/get'
  response = requests.get(url)
  ```

  ------

  ### 2. `params`（查询参数 / Query Parameters）

  - **说明**：用于传递 URL 中的查询字符串参数（即 `?key1=value1&key2=value2`这种格式）。`requests`会自动将字典格式的参数编码并拼接到 URL 上。
  - **类型**：`dict`、`bytes`或可迭代对象
  - **传入方式**：传入一个字典，requests 自动编码
  - **示例**：

  ```
  params = {
      'name': 'Alice',
      'age': 25,
      'city': 'Beijing'
  }
  
  response = requests.get('https://httpbin.org/get', params=params)
  print(response.url)
  # 输出类似：https://httpbin.org/get?name=Alice&age=25&city=Beijing
  ```

  - **注意**：参数会被自动进行 URL 编码（如空格变成 `%20`等），无需手动处理。

  ------

  ### 3. `headers`（请求头）

  - **说明**：用来设置 HTTP 请求头（HTTP Headers），常用于模拟浏览器、传递身份信息、指定内容类型等。
  - **类型**：`dict`
  - **常见用途**：
    - 模拟浏览器访问（设置 `User-Agent`）
    - 传递认证 Token（如 `Authorization`）
    - 指定接受的内容类型（如 `Accept: application/json`）
  - **示例**：

  ```
  headers = {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
      'Accept': 'application/json',
      'X-Custom-Header': 'MyValue'
  }
  
  response = requests.get('https://httpbin.org/headers', headers=headers)
  print(response.json())  # 查看服务器收到的请求头
  ```

  - **提示**：可以通过访问如 `https://httpbin.org/headers`的服务查看你发送的请求头信息。

  ------

  ### 4. `cookies`（Cookies）

  - **说明**：用于在请求中附带 Cookies 信息，可以是字典，也可以是 `requests.cookies.RequestsCookieJar`对象。
  - **类型**：`dict`或 `RequestsCookieJar`
  - **示例（字典方式）**：

  ```
  cookies = {
      'session_id': 'abc123',
      'user_token': 'xyz'
  }
  
  response = requests.get('https://httpbin.org/cookies', cookies=cookies)
  print(response.json())
  ```

  - **输出示例**：

  ```
  {
    "cookies": {
      "session_id": "abc123",
      "user_token": "xyz"
    }
  }
  ```

  - **用途**：维持登录状态、个性化请求等。

  ------

  ### 5. `auth`（HTTP 基本认证）

  - **说明**：用于 HTTP 基本身份验证（Basic Authentication），传入一个元组 `(username, password)`。
  - **类型**：`tuple`
  - **示例**：

  ```
  response = requests.get(
      'https://httpbin.org/basic-auth/user/pass',
      auth=('user', 'pass')
  )
  print(response.status_code)  # 200 表示认证成功
  ```

  - **适用场景**：一些老旧的 API 或内部服务可能使用 Basic Auth。

  ------

  ### 6. `timeout`（超时时间）

  - **说明**：设置请求超时时间，单位为**秒**。可以是一个浮点数或元组 `(连接超时, 读取超时)`。
  - **类型**：`float`或 `tuple`
  - **用途**：防止因服务器无响应导致程序一直等待。
  - **示例**：

  ```
  # 设置总的超时时间为 5 秒
  response = requests.get('https://httpbin.org/delay/10', timeout=5)
  # 如果 5 秒内没有响应，会抛出 Timeout 异常
  ```

  - 或者分开设置连接和读取超时：

  ```
  # (连接超时, 读取超时)
  response = requests.get('https://httpbin.org/delay/10', timeout=(3.0, 7.0))
  ```

  - **推荐**：**总是设置 timeout**，避免请求卡死。

  ------

  ### 7. `allow_redirects`（是否允许重定向）

  - **说明**：是否自动跟随 HTTP 重定向（状态码 3xx），默认是 `True`。
  - **类型**：`bool`
  - **示例**：

  ```
  # 不允许重定向
  response = requests.get('https://httpbin.org/redirect/1', allow_redirects=False)
  print(response.status_code)  # 302，不跳转
  ```

  - 如果设置为 `False`，遇到重定向将不会自动跳转，你可以手动处理。

  ------

  ### 8. `proxies`（代理设置）

  - **说明**：设置 HTTP 或 HTTPS 请求的代理，常用于翻墙、访问受限资源或隐藏真实 IP。
  - **类型**：`dict`
  - **示例**：

  ```
  proxies = {
      'http': 'http://127.0.0.1:8080',
      'https': 'http://127.0.0.1:8080',
  }
  
  response = requests.get('https://httpbin.org/ip', proxies=proxies)
  print(response.json())  # 查看返回的 IP，应该是代理的 IP
  ```

  - **用途**：科学上网、访问内网、防止 IP 被封等。

  ------

  ### 9. `verify`（SSL 证书验证）

  - **说明**：是否验证 SSL 证书，主要用于 HTTPS 请求。默认是 `True`，即开启验证。
  - **类型**：`bool`或 `str`
  - **示例**：

  ```
  # 关闭 SSL 证书验证（不推荐，仅用于测试环境）
  response = requests.get('https://expired.badssl.com/', verify=False)
  ```

  - 如果设为 `False`，则表示不验证服务器的 SSL 证书（比如自签名证书），但有安全风险。
  - 也可以传入一个 CA 证书路径（字符串）来使用自定义证书：

  ```
  response = requests.get('https://example.com', verify='/path/to/cert.pem')
  ```

  ------

  ### 10. `stream`（流式下载）

  - **说明**：是否以流的方式下载响应内容。默认为 `False`，即一次性加载全部内容到内存。
  - **类型**：`bool`
  - **用途**：当下载大文件时，建议设为 `True`，然后通过 `response.iter_content()`逐步读取，节省内存。
  - **示例**：

  ```
  response = requests.get('https://example.com/large-file.zip', stream=True)
  with open('large-file.zip', 'wb') as f:
      for chunk in response.iter_content(chunk_size=8192):
          f.write(chunk)
  ```

  - **好处**：避免大文件占用过多内存。

  ------

  ### 11. `cert`（客户端证书）

  - **说明**：如果服务器要求客户端提供证书进行双向 TLS/SSL 认证，可以通过该参数指定客户端证书文件。
  - **类型**：`str`或 `tuple`
  - **示例**：

  ```
  # 传入单个证书文件路径
  response = requests.get('https://example.com', cert='/path/client.cert')
  
  # 或者同时传入证书和私钥文件
  response = requests.get('https://example.com', cert=('/path/client.cert', '/path/client.key'))
  ```

  - **适用场景**：企业级 API、金融、内部系统等需要客户端证书鉴权的场景。

  ------

  ## 三、Response 对象常用属性和方法

  调用 `requests.get()`后，返回的是一个 `Response`对象，常用属性/方法如下：

  | 属性/方法                     | 说明                                                     |
  | ----------------------------- | -------------------------------------------------------- |
  | `response.status_code`        | HTTP 响应状态码，如 200、404、500 等                     |
  | `response.text`               | 响应内容的文本形式（str，适合文本如 HTML/JSON）          |
  | `response.content`            | 响应内容的二进制形式（bytes，适合图片、文件等）          |
  | `response.json()`             | 将 JSON 格式的响应内容解析为 Python 对象                 |
  | `response.headers`            | 响应头信息，类型为字典                                   |
  | `response.url`                | 最终请求的 URL（含参数）                                 |
  | `response.encoding`           | 响应的编码方式，可手动修改如 `response.encoding='utf-8'` |
  | `response.raise_for_status()` | 如果状态码不是 2xx，抛出异常，用于判断请求是否成功       |

  ------

  ## 四、完整示例代码

  ```
  import requests
  
  url = 'https://httpbin.org/get'
  params = {'key1': 'value1', 'key2': 'value2'}
  headers = {'User-Agent': 'MyApp/1.0', 'Accept': 'application/json'}
  
  try:
      response = requests.get(
          url,
          params=params,
          headers=headers,
          timeout=5,
          allow_redirects=True
      )
      response.raise_for_status()  # 检查是否请求成功
  
      print('状态码:', response.status_code)
      print('响应URL:', response.url)
      print('响应内容(JSON):', response.json())
  
  except requests.exceptions.RequestException as e:
      print('请求出错:', e)
  ```

  ------

  ## 五、总结

  | 功能需求               | 使用参数           | 说明                               |
  | ---------------------- | ------------------ | ---------------------------------- |
  | 发送 GET 请求          | `url`（必需）      | 目标地址                           |
  | 传递查询参数           | `params=dict`      | 自动拼接到 URL 上，如 ?key=value   |
  | 模拟浏览器/传 Token    | `headers=dict`     | 设置 User-Agent、Authorization 等  |
  | 带 Cookies 访问        | `cookies=dict`     | 用于身份保持                       |
  | 身份认证               | `auth=(user, pwd)` | HTTP Basic Auth                    |
  | 控制超时               | `timeout=5`        | 防止请求卡死                       |
  | 处理重定向             | `allow_redirects`  | 是否自动跳转                       |
  | 使用代理               | `proxies=dict`     | 设置 HTTP/HTTPS 代理               |
  | 忽略 SSL 证书          | `verify=False`     | 仅限测试，有安全风险               |
  | 下载大文件（节省内存） | `stream=True`      | 流式下载，配合 iter_content() 使用 |
  | 客户端证书认证         | `cert=('/path')`   | 双向 TLS 认证时使用                |

  ------

  🔧 **提示：** 在实际项目中，推荐将请求相关的代码封装成函数或类，统一管理 URL、参数、异常、重试等逻辑，提高代码的可维护性和复用性。

  ------

  如果你有具体想调用的 API 场景（比如调用 GitHub API、爬取某个网站、对接某个第三方服务等），欢迎告诉我，我可以为你定制更实际的代码示例！
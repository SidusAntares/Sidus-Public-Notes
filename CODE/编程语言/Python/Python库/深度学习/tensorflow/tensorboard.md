TensorBoard 是一个强大的工具，它用于可视化 TensorFlow 程序中的计算图、指标、模型图等。TensorBoard 通过读取 TensorFlow 运行期间生成的日志文件来展示这些信息。在 TensorFlow 中，`tf.summary` 模块提供了一系列方法，用于在训练过程中记录不同类型的数据。

以下是 `tf.summary` 模块中的三个常用成员方法：`tf.summary.scalar`、`tf.summary.histogram` 和 `tf.summary.image`，以及它们的使用示例。

### 1. `tf.summary.scalar`

`tf.summary.scalar` 用于记录单个的标量值（如损失、准确率等）。这对于监控训练过程中的关键指标非常有用。

**使用示例**：

```python
import tensorflow as tf

# 创建一个 SummaryWriter，指定日志目录
log_dir = "logs/scalar_example"
summary_writer = tf.summary.create_file_writer(log_dir)

# 在一个训练循环中记录标量值
for step in range(100):
    # 假设这是你的损失值
    loss_value = step * 0.1
    
    # 使用 tf.summary.scalar 记录损失值
    with summary_writer.as_default():
        tf.summary.scalar('loss', loss_value, step=step)

# 刷新并关闭 SummaryWriter
summary_writer.flush()
summary_writer.close()
```

### 2. `tf.summary.histogram`

`tf.summary.histogram` 用于记录变量的直方图分布。这对于监控权重和偏置的分布变化非常有用。

**使用示例**：

```python
import tensorflow as tf
import numpy as np

# 创建一个 SummaryWriter
log_dir = "logs/histogram_example"
summary_writer = tf.summary.create_file_writer(log_dir)

# 生成一些随机权重数据
weights = np.random.randn(1000)

# 在一个训练循环中记录直方图
for step in range(10):
    # 对权重进行一些更新（这里只是示例，实际中会是训练过程）
    weights += np.random.randn(1000) * 0.01
    
    # 使用 tf.summary.histogram 记录权重直方图
    with summary_writer.as_default():
        tf.summary.histogram('weights', weights, step=step)

# 刷新并关闭 SummaryWriter
summary_writer.flush()
summary_writer.close()
```

### 3. `tf.summary.image`

`tf.summary.image` 用于记录图像数据。这对于监控输入数据、模型输出或生成对抗网络（GANs）中的生成图像非常有用。

**使用示例**：

```python
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# 创建一个 SummaryWriter
log_dir = "logs/image_example"
summary_writer = tf.summary.create_file_writer(log_dir)

# 生成一些随机图像数据（这里使用随机噪声作为示例）
height, width = 28, 28
images = np.random.randn(10, height, width, 3).astype(np.float32)  # 10张28x28的RGB图像

# 归一化图像数据到[0, 1]范围（对于RGB图像，每个通道）
images /= images.max()

# 在一个训练循环中记录图像
for step in range(1):  # 通常只记录一次或几次，作为示例这里只记录一次
    # 使用 tf.summary.image 记录图像
    with summary_writer.as_default():
        tf.summary.image('generated_images', images, step=step, max_outputs=10)

# 刷新并关闭 SummaryWriter
summary_writer.flush()
summary_writer.close()
```

**注意**：在实际使用中，你需要运行 TensorBoard 来查看这些日志。可以通过在命令行中运行 `tensorboard --logdir=logs`（将 `logs` 替换为你的日志目录）来启动 TensorBoard，并在浏览器中访问 `http://localhost:6006` 来查看可视化结果。

此外，上面的示例代码是为了说明如何使用这些方法而编写的，实际使用中你可能需要根据你的具体任务和模型来修改这些代码。
Pytorch张量可以非常有效的转换为NumPy数组，反之亦然

从张量得到一个NumPy数组

```py
points = torch.ones(3, 4)
points_np = points.numpy()
points_np
# out:
array([[1., 1., 1., 1.],
       [1., 1., 1., 1.],
       [1., 1., 1., 1.]], dtype=float32)
```

将返回一个大小、形状和数字类型都与代码对应的NumPy数组。返回的数组与张量存储共享相同的底层缓冲区，即只要数据位于CPU上的RAM上，就可以有效地执行numpy（）方法，而且基本上不需要任何开销，还意味着修改NumPy数组将导致原始张量的变化。如果张量是在GPU上存储的，pytorch将把张量的内容复制到CPU上分配的NumPy数组中

反之，我们可以从一个NumPy数组中获得一个pytorch张量

```py
points = torch.from_numpy(points_np)
```


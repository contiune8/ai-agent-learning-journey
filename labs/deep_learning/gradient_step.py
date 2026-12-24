"""从小批平均梯度到一次标量更新。所有小批使用同一组参数。"""

from collections.abc import Callable, Iterable, Sequence


def mean_gradient(batches: Iterable[tuple[int, float]]) -> float:
    """输入为 (样本数, 小批平均梯度)，每个样本的权重相同。"""
    grad_sum = 0.0
    sample_count = 0
    for size, batch_mean in batches:
        if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
            raise ValueError("小批样本数必须为正整数")
        grad_sum += size * batch_mean
        sample_count += size
    if not sample_count:
        raise ValueError("需要至少一个小批")
    return grad_sum / sample_count


def update(weight: float, gradient: float, learning_rate: float) -> float:
    return weight - learning_rate * gradient


def update_vector(
    weights: Sequence[float],
    gradients: Sequence[float],
    learning_rate: float,
) -> list[float]:
    """让每个权重只使用同一位置的梯度完成一步更新。"""
    if len(weights) != len(gradients):
        raise ValueError("权重和梯度的分量数必须相同")
    return [
        update(weight, gradient, learning_rate)
        for weight, gradient in zip(weights, gradients, strict=True)
    ]


def quadratic_step(weight: float, learning_rate: float) -> tuple[float, float]:
    """对 L(w) = w² 做一步梯度下降，返回新权重和新损失。"""
    after = update(weight, 2 * weight, learning_rate)
    return after, after**2


def cubic_center_difference(weight: float, step: float) -> float:
    """用中心差分估计 L(w) = w³ 在 ``weight`` 处的梯度。"""
    if step <= 0:
        raise ValueError("差分步长必须为正数")
    return ((weight + step) ** 3 - (weight - step) ** 3) / (2 * step)


def within_tolerance(
    calculated: float,
    reference: float,
    *,
    absolute: float,
    relative: float = 0.0,
) -> bool:
    """按 NumPy ``isclose`` 的参考值方向检查一个标量。"""
    if absolute < 0 or relative < 0:
        raise ValueError("容差不能为负数")
    return abs(calculated - reference) <= absolute + relative * abs(reference)


def numeric_gradients(
    loss: Callable[[list[float]], float],
    weights: list[float],
    *,
    step: float = 1e-4,
) -> list[float]:
    """逐个扰动权重计算中心差分，并保证正常或异常退出时恢复参数。"""
    if step <= 0:
        raise ValueError("差分步长必须为正数")
    before = weights.copy()
    gradients = []
    try:
        for index in range(len(weights)):
            old = weights[index]
            try:
                weights[index] = old + step
                right = loss(weights)
                weights[index] = old - step
                left = loss(weights)
            finally:
                weights[index] = old
            gradients.append((right - left) / (2 * step))
        return gradients
    finally:
        weights[:] = before


def check_gradient_components(
    numeric: Sequence[float],
    analytic: Sequence[float],
    *,
    absolute: float = 1e-3,
) -> list[bool]:
    """逐分量比较，避免汇总值相互抵消后掩盖错误。"""
    if len(numeric) != len(analytic):
        raise ValueError("两组梯度的分量数必须相同")
    return [
        within_tolerance(calculated, reference, absolute=absolute)
        for calculated, reference in zip(numeric, analytic, strict=True)
    ]


def failed_gradient_indices(
    numeric: Sequence[float],
    analytic: Sequence[float],
    *,
    absolute: float = 1e-3,
) -> list[int]:
    """返回没有通过逐分量检查的展平索引。"""
    checks = check_gradient_components(numeric, analytic, absolute=absolute)
    return [index for index, passed in enumerate(checks) if not passed]


def worst_failed_gradient_index(
    numeric: Sequence[float],
    analytic: Sequence[float],
    *,
    absolute: float = 1e-3,
) -> int | None:
    """在失败分量中返回绝对误差最大的展平索引；全部通过时返回 ``None``。"""
    failed = failed_gradient_indices(numeric, analytic, absolute=absolute)
    if not failed:
        return None
    return max(failed, key=lambda index: abs(numeric[index] - analytic[index]))


def flat_index_to_coordinate(index: int, shape: tuple[int, int]) -> tuple[int, int]:
    """把按行展平的索引还原为二维权重矩阵的坐标。"""
    rows, columns = shape
    if rows <= 0 or columns <= 0:
        raise ValueError("矩阵行列数必须为正数")
    if index < 0 or index >= rows * columns:
        raise IndexError("展平索引超出矩阵范围")
    return divmod(index, columns)


def write_weights_in_place(weights: list[float], new_values: Sequence[float]) -> None:
    """原地写回整组权重，让已有的数组引用也能读到新值。"""
    if len(weights) != len(new_values):
        raise ValueError("新旧权重的分量数必须相同")
    weights[:] = new_values


def linear_score(
    weights: Sequence[float],
    features: Sequence[float],
    *,
    bias: float = 0.0,
) -> float:
    """计算一个离线仿射模型的分数 ``w·x + b``。"""
    if len(weights) != len(features):
        raise ValueError("权重和特征的分量数必须相同")
    return sum(weight * feature for weight, feature in zip(weights, features, strict=True)) + bias


def probe_linear_weight(
    predict_score: Callable[[list[float]], float],
    *,
    dimension: int,
    index: int,
) -> float:
    """用单位向量分数减零向量分数，隔离带偏置线性模型的一个权重。"""
    if dimension <= 0:
        raise ValueError("特征维数必须为正数")
    if index < 0 or index >= dimension:
        raise IndexError("权重索引超出特征范围")
    baseline = [0.0] * dimension
    probe = baseline.copy()
    probe[index] = 1.0
    return predict_score(probe) - predict_score(baseline)


def probe_linear_parameters(
    predict_score: Callable[[list[float]], float],
    *,
    dimension: int,
) -> tuple[list[float], float]:
    """用零向量和单位向量恢复离线仿射模型的权重与偏置。"""
    if dimension <= 0:
        raise ValueError("特征维数必须为正数")
    baseline = [0.0] * dimension
    bias = predict_score(baseline)
    weights = []
    for index in range(dimension):
        probe = baseline.copy()
        probe[index] = 1.0
        weights.append(predict_score(probe) - bias)
    return weights, bias


def stale_weight_is_detectable(
    old_weight: float,
    new_weight: float,
    feature: float,
    *,
    absolute: float,
) -> bool:
    """判断给定输入能否在绝对容差下暴露仍使用旧权重的问题。"""
    old_score = old_weight * feature
    new_score = new_weight * feature
    return not within_tolerance(old_score, new_score, absolute=absolute)


if __name__ == "__main__":
    batches = [(2, 0.4), (4, -0.05)]
    for copies in (1, 2):
        gradient = mean_gradient(batches * copies)
        after = update(1.0, gradient, 0.1)
        print(f"样本数 {6 * copies:2d} | 平均梯度 {gradient:.2f} | 新权重 {after:.2f}")

    print("从 w = 1 出发，固定损失函数 L(w) = w^2")
    for rate in (0.5, 0.75, 1.0, 1.5):
        after, loss = quadratic_step(1.0, rate)
        print(f"学习率 {rate:.2f} | 新权重 {after:5.2f} | 新损失 {loss:.2f}")

    print("中心差分检查 L(w) = w^3 在 w = 1 处的梯度")
    for step in (0.05, 0.025):
        numeric = cubic_center_difference(1.0, step)
        print(f"步长 {step:.3f} | 数值梯度 {numeric:.6f} | 误差 {numeric - 3:.6f}")

    numeric = [1.0, 0.0, -1.0, 0.5, 0.0, -0.8]
    analytic = [0.96, 0.0, -1.12, 0.5, 0.0, -1.0]
    failed = failed_gradient_indices(numeric, analytic)
    worst = worst_failed_gradient_index(numeric, analytic)
    coordinate = flat_index_to_coordinate(worst, (3, 2)) if worst is not None else None
    print(f"失败索引 {failed} | 最大误差索引 {worst} | 矩阵坐标 {coordinate}")

    weights = [1.00, 2.00]
    reference = weights
    write_weights_in_place(weights, [0.99, 2.02])
    predictor = lambda features: linear_score(reference, features, bias=0.3)
    observed = [probe_linear_weight(predictor, dimension=2, index=i) for i in range(2)]
    print(f"原地写回后引用读到 {reference} | 单位向量探针读到 {observed}")

    faulty_predictor = lambda features: linear_score([0.99, 2.00], features, bias=0.32)
    parameters = probe_linear_parameters(faulty_predictor, dimension=2)
    stepped = update_vector([1.00, 2.00], [-0.3, -0.2], 0.1)
    print(f"参数探针读到 权重={parameters[0]}, 偏置={parameters[1]:.2f}")
    print(f"按位置使用梯度后的权重 {stepped}")

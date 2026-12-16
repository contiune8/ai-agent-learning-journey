"""从小批平均梯度到一次标量更新。所有小批使用同一组参数。"""

from collections.abc import Iterable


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

import unittest

from labs.deep_learning.gradient_step import (
    cubic_center_difference,
    check_gradient_components,
    failed_gradient_indices,
    flat_index_to_coordinate,
    linear_score,
    mean_gradient,
    numeric_gradients,
    probe_linear_weight,
    probe_linear_parameters,
    quadratic_step,
    stale_weight_is_detectable,
    update,
    update_vector,
    within_tolerance,
    worst_failed_gradient_index,
    write_weights_in_place,
)


class GradientStepTests(unittest.TestCase):
    def test_unequal_batches_weight_each_sample_equally(self):
        # 两批分别贡献 +0.6 和 -0.6。直接平均两个均值会误得 0.05。
        self.assertAlmostEqual(mean_gradient([(2, 0.3), (3, -0.2)]), 0.0)

    def test_batch_order_does_not_change_the_denominator(self):
        batches = [(2, 0.0), (3, 0.2)]
        for order in (batches, batches[::-1]):
            self.assertAlmostEqual(mean_gradient(order), 0.12)

    def test_empty_or_invalid_counts_are_rejected(self):
        for batches in ([], [(0, 0.5)], [(-1, 0.5)], [(1.5, 0.5)]):
            with self.subTest(batches=batches), self.assertRaises(ValueError):
                mean_gradient(batches)

    def test_duplicate_samples_preserve_one_step(self):
        batches = [(2, 0.4), (4, -0.05)]
        w6 = update(1.0, mean_gradient(batches), 0.1)
        w12 = update(1.0, mean_gradient(batches * 2), 0.1)
        self.assertAlmostEqual(w6, 0.99)
        self.assertAlmostEqual(w12, w6)

    def test_signed_delta_checks_direction_and_size(self):
        for before, expected in ((1.0, -0.2), (-1.0, 0.2), (0.0, 0.0)):
            with self.subTest(before=before):
                after, _ = quadratic_step(before, 0.1)
                self.assertAlmostEqual(after - before, expected)

    def test_loss_at_and_beyond_the_boundaries(self):
        for rate, expected in ((0, 1), (0.5, 0), (0.75, 0.25), (1, 1), (1.5, 4)):
            with self.subTest(rate=rate):
                _, loss = quadratic_step(1.0, rate)
                self.assertAlmostEqual(loss, expected)

    def test_center_difference_error_scales_with_step_squared(self):
        coarse_error = cubic_center_difference(1.0, 0.05) - 3.0
        fine_error = cubic_center_difference(1.0, 0.025) - 3.0
        self.assertAlmostEqual(coarse_error, 0.05**2)
        self.assertAlmostEqual(fine_error, 0.025**2)
        self.assertAlmostEqual(fine_error / coarse_error, 0.25)

    def test_center_difference_rejects_non_positive_step(self):
        for step in (0, -0.1):
            with self.subTest(step=step), self.assertRaises(ValueError):
                cubic_center_difference(1.0, step)

    def test_one_tolerance_accepts_correct_and_rejects_wrong_gradient(self):
        numeric = cubic_center_difference(1.0, 0.025)
        self.assertTrue(within_tolerance(3.0, numeric, absolute=0.001))
        self.assertFalse(within_tolerance(3.004, numeric, absolute=0.001))

    def test_relative_tolerance_cannot_help_when_reference_is_zero(self):
        self.assertFalse(within_tolerance(0.0001, 0.0, absolute=0, relative=0.01))
        self.assertTrue(within_tolerance(0.0001, 0.0, absolute=0.0001, relative=0.01))

    def test_each_weight_is_checked_at_the_same_asymmetric_point(self):
        weights = [2.0, 3.0]
        numeric = numeric_gradients(lambda values: values[0] * values[1], weights)
        self.assertEqual(weights, [2.0, 3.0])
        self.assertEqual(check_gradient_components(numeric, [3.0, 2.0]), [True, True])
        self.assertEqual(check_gradient_components(numeric, [2.0, 3.0]), [False, False])

    def test_weights_are_restored_when_loss_raises(self):
        weights = [1.0, -0.3]

        def broken_loss(values):
            if values[1] < -0.3:
                raise RuntimeError("教学用损失异常")
            return values[0] * values[1]

        with self.assertRaises(RuntimeError):
            numeric_gradients(broken_loss, weights, step=0.01)
        self.assertEqual(weights, [1.0, -0.3])

    def test_equal_means_do_not_hide_component_errors(self):
        numeric = [1.0, -1.0]
        analytic = [0.9, -0.9]
        self.assertAlmostEqual(sum(numeric) / 2, sum(analytic) / 2)
        self.assertEqual(check_gradient_components(numeric, analytic), [False, False])

    def test_failed_indices_preserve_original_component_positions(self):
        numeric = [1.0, 2.0002, 3.0]
        analytic = [0.96, 2.0, 3.12]
        self.assertEqual(failed_gradient_indices(numeric, analytic), [0, 2])
        self.assertEqual(worst_failed_gradient_index(numeric, analytic), 2)

    def test_all_components_pass_has_no_worst_failure(self):
        self.assertIsNone(worst_failed_gradient_index([1.0, 2.0], [1.0, 2.0002]))

    def test_flat_index_uses_column_count_for_row_major_matrix(self):
        self.assertEqual(flat_index_to_coordinate(5, (3, 2)), (2, 1))
        self.assertEqual(flat_index_to_coordinate(4, (2, 3)), (1, 1))
        with self.assertRaises(IndexError):
            flat_index_to_coordinate(6, (3, 2))

    def test_in_place_write_is_visible_through_existing_reference(self):
        weights = [1.00, 2.00]
        reference = weights
        write_weights_in_place(weights, [0.99, 2.02])
        self.assertIs(reference, weights)
        self.assertEqual(reference, [0.99, 2.02])

    def test_in_place_write_rejects_partial_weight_vector(self):
        with self.assertRaises(ValueError):
            write_weights_in_place([1.0, 2.0], [0.99])

    def test_basis_probe_isolates_each_weight_despite_bias(self):
        predictor = lambda features: linear_score([0.99, 2.02], features, bias=0.3)
        self.assertAlmostEqual(probe_linear_weight(predictor, dimension=2, index=0), 0.99)
        self.assertAlmostEqual(probe_linear_weight(predictor, dimension=2, index=1), 2.02)

    def test_one_score_can_hide_stale_weight_behind_wrong_bias(self):
        expected = lambda features: linear_score([0.99, 2.02], features, bias=0.30)
        faulty = lambda features: linear_score([0.99, 2.00], features, bias=0.32)
        self.assertAlmostEqual(expected([0.0, 1.0]), faulty([0.0, 1.0]))
        for predictor, expected_weights, expected_bias in (
            (expected, [0.99, 2.02], 0.30),
            (faulty, [0.99, 2.00], 0.32),
        ):
            with self.subTest(expected_weights=expected_weights):
                observed_weights, observed_bias = probe_linear_parameters(
                    predictor, dimension=2
                )
                self.assertAlmostEqual(observed_bias, expected_bias)
                for observed, expected_weight in zip(
                    observed_weights, expected_weights, strict=True
                ):
                    self.assertAlmostEqual(observed, expected_weight)

    def test_vector_update_uses_the_matching_gradient_component(self):
        expected = update_vector([1.00, 2.00], [-0.3, -0.2], 0.1)
        broadcast_second = update_vector([1.00, 2.00], [-0.2, -0.2], 0.1)
        self.assertEqual(expected, [1.03, 2.02])
        self.assertEqual(broadcast_second[1], expected[1])
        self.assertNotEqual(broadcast_second[0], expected[0])

    def test_vector_update_rejects_mismatched_shapes(self):
        with self.assertRaises(ValueError):
            update_vector([1.0, 2.0], [-0.3], 0.1)

    def test_stale_weight_detection_has_a_strict_tolerance_boundary(self):
        self.assertFalse(stale_weight_is_detectable(1.00, 0.99, 0.00, absolute=0.00020))
        self.assertFalse(stale_weight_is_detectable(1.00, 0.99, 0.02, absolute=0.00020))
        for feature in (0.1, -0.1):
            with self.subTest(feature=feature):
                self.assertTrue(
                    stale_weight_is_detectable(1.00, 0.99, feature, absolute=0.00020)
                )

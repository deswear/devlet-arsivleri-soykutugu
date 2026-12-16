"""Boundary tests for the crop-box geometry, without image I/O."""

import unittest

from scripts.crop_and_verify import compute_safe_crop_box


class TestCropGeometry(unittest.TestCase):
    def test_pixel_box_clamps_to_image_right_and_bottom_edges(self):
        box = compute_safe_crop_box(100, 80, "90,70,130,100")

        self.assertEqual(box, (90, 70, 100, 80, 10, 10))

    def test_box_with_no_width_or_height_after_clamping_is_rejected(self):
        for coordinates in ("110,10,130,20", "10,90,20,100"):
            with self.subTest(coordinates=coordinates):
                with self.assertRaises(ValueError):
                    compute_safe_crop_box(100, 80, coordinates)

    def test_single_pixel_crop_keeps_both_output_dimensions_positive(self):
        box = compute_safe_crop_box(100, 80, "10,10,11,11", zoom=0.1)

        self.assertEqual(box, (10, 10, 11, 11, 1, 1))

    def test_output_area_equal_to_pixel_limit_is_allowed(self):
        box = compute_safe_crop_box(4000, 4000, "0,0,1,1", zoom=2.0)

        self.assertEqual(box, (0, 0, 4000, 4000, 8000, 8000))

    def test_output_area_over_pixel_limit_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "toplam piksel"):
            compute_safe_crop_box(4001, 4000, "0,0,1,1", zoom=2.0)


if __name__ == "__main__":
    unittest.main()

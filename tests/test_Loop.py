"""Automatically generated test cases for Loop_Properties dataclass."""

from dataclasses import FrozenInstanceError, replace
from typing import get_type_hints
from unittest import TestCase

from knit_graphs.Loop import Loop_Properties


class TestLoopProperties(TestCase):
    def test_follow_length_defaults_to_prior_length(self):
        self.assertEqual(Loop_Properties().follow_length, 1)
        self.assertEqual(Loop_Properties(prior_length=5).follow_length, 5)
        self.assertEqual(Loop_Properties(7).follow_length, 7)
        self.assertEqual(Loop_Properties(prior_length=0).follow_length, 0)

    def test_follow_length_annotation_is_int(self):
        self.assertIs(get_type_hints(Loop_Properties)["follow_length"], int)

    def test_explicit_follow_length_is_preserved(self):
        properties = Loop_Properties(prior_length=4, follow_length=6)
        self.assertEqual(properties.follow_length, 6)
        self.assertFalse(properties.balanced)

        zero_follow_length = Loop_Properties(prior_length=4, follow_length=0)
        self.assertEqual(zero_follow_length.follow_length, 0)

    def test_computed_properties(self):
        properties = Loop_Properties(prior_length=3)
        self.assertEqual(properties.loop_size, 6)
        self.assertTrue(properties.balanced)

    def test_equality_and_hash(self):
        properties = Loop_Properties(prior_length=3)
        equal_properties = Loop_Properties(prior_length=3, follow_length=3)
        self.assertEqual(properties, equal_properties)
        self.assertEqual(hash(properties), hash(equal_properties))
        self.assertNotEqual(properties, Loop_Properties(prior_length=3, follow_length=4))

    def test_frozen_and_replace(self):
        properties = Loop_Properties(prior_length=3)
        with self.assertRaises(FrozenInstanceError):
            # noinspection dataclass
            properties.follow_length = 4

        replacement = replace(properties, prior_length=4, follow_length=6)
        self.assertEqual(replacement, Loop_Properties(prior_length=4, follow_length=6))

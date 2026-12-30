"""Tests for Threat Detector"""

from sentinel_ai.detector import ThreatDetector


def test_detector():
    detector = ThreatDetector()
    result = detector.detect({})
    assert result['threats_detected'] == 0

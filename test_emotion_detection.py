import unittest
from emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    
    def test_emotion_detector_joy(self):
        result = emotion_detector("I am so happy and excited!")
        self.assertEqual(result['dominant_emotion'], 'joy')
    
    def test_emotion_detector_anger(self):
        result = emotion_detector("I am really angry about this situation!")
        self.assertEqual(result['dominant_emotion'], 'anger')
    
    def test_emotion_detector_sadness(self):
        result = emotion_detector("I feel so sad and lonely.")
        self.assertEqual(result['dominant_emotion'], 'sadness')
    
    def test_emotion_detector_fear(self):
        result = emotion_detector("I am scared of what might happen.")
        self.assertEqual(result['dominant_emotion'], 'fear')
    
    def test_emotion_detector_disgust(self):
        result = emotion_detector("This food tastes disgusting!")
        self.assertEqual(result['dominant_emotion'], 'disgust')

if __name__ == '__main__':
    unittest.main()

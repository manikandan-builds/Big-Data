"""
Test script for the paper classifier
Tests the classifier without Kafka/Spark
"""
import os
from paper_classifier import PaperClassifier


def test_classifier():
    """Test the classifier with sample text"""
    print("=" * 60)
    print("Testing Paper Classifier")
    print("=" * 60)
    
    # Initialize classifier
    print("\nInitializing classifier...")
    classifier = PaperClassifier()
    print("✓ Classifier initialized")
    
    # Test cases
    test_cases = [
        {
            "title": "Deep Convolutional Neural Networks for Image Classification",
            "text": """This paper presents a novel approach to image classification 
            using deep convolutional neural networks (CNNs). We propose a new 
            architecture with multiple layers and attention mechanisms. The model 
            achieves state-of-the-art results on ImageNet dataset using transfer 
            learning and data augmentation techniques."""
        },
        {
            "title": "Scalable Data Processing with Apache Spark and Hadoop",
            "text": """We present a distributed data processing framework using 
            Apache Spark and Hadoop for large-scale data analytics. The system 
            handles petabytes of data using MapReduce paradigm and provides 
            real-time stream processing capabilities. We demonstrate the 
            scalability on various big data benchmarks."""
        },
        {
            "title": "IoT-Based Smart Home Automation Using Wireless Sensors",
            "text": """This research proposes an Internet of Things (IoT) based 
            smart home system using wireless sensor networks. The system uses 
            MQTT protocol for communication between sensors and actuators. 
            We implement edge computing for real-time decision making and 
            demonstrate energy efficiency in smart devices."""
        },
        {
            "title": "Cloud-Native Microservices Architecture on Kubernetes",
            "text": """We present a cloud-native architecture for deploying 
            microservices on Kubernetes clusters. The system uses Docker 
            containers and implements auto-scaling based on load. We evaluate 
            the performance on AWS, Azure, and Google Cloud Platform, 
            demonstrating high availability and fault tolerance."""
        },
        {
            "title": "Random Forest and SVM for Classification Tasks",
            "text": """This paper compares machine learning algorithms including 
            Random Forest and Support Vector Machines (SVM) for classification. 
            We perform feature engineering and cross-validation to optimize 
            model performance. The results show that ensemble methods achieve 
            better accuracy on structured datasets."""
        }
    ]
    
    print("\n" + "=" * 60)
    print("Running Test Cases")
    print("=" * 60)
    
    results = []
    for i, test in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Title: {test['title']}")
        
        category, confidence = classifier.classify_paper(test['text'], test['title'])
        
        print(f"✓ Category: {category}")
        print(f"  Confidence: {confidence:.2f}")
        
        results.append({
            "title": test['title'],
            "category": category,
            "confidence": confidence
        })
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    category_counts = {}
    for result in results:
        cat = result['category']
        category_counts[cat] = category_counts.get(cat, 0) + 1
    
    print("\nClassification Distribution:")
    for category, count in sorted(category_counts.items()):
        print(f"  {category}: {count}")
    
    avg_confidence = sum(r['confidence'] for r in results) / len(results)
    print(f"\nAverage Confidence: {avg_confidence:.2f}")
    
    print("\n" + "=" * 60)
    print("✓ All tests completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        test_classifier()
    except Exception as e:
        print(f"\n✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()

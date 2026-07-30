#!/usr/bin/env python3
"""
Basic validation tests for confluent-kafka on z/OS

These tests verify that the package is properly installed and the C extensions
are working correctly without requiring a running Kafka broker.
"""

import sys
import traceback


def test_import():
    """Test that the package can be imported"""
    print("Test 1: Import confluent_kafka module...")
    try:
        import confluent_kafka
        print("  ✓ Successfully imported confluent_kafka")
        print(f"  Version: {confluent_kafka.version()}")
        return True
    except Exception as e:
        print(f"  ✗ Failed to import: {e}")
        traceback.print_exc()
        return False


def test_librdkafka_version():
    """Test that librdkafka version can be retrieved"""
    print("\nTest 2: Check librdkafka version...")
    try:
        import confluent_kafka
        version = confluent_kafka.libversion()
        print(f"  ✓ librdkafka version: {version}")
        return True
    except Exception as e:
        print(f"  ✗ Failed to get librdkafka version: {e}")
        traceback.print_exc()
        return False


def test_producer_creation():
    """Test that a Producer can be instantiated"""
    print("\nTest 3: Create Producer instance...")
    try:
        from confluent_kafka import Producer
        # Create producer with minimal config (won't connect)
        producer = Producer({'bootstrap.servers': 'localhost:9092'})
        print("  ✓ Successfully created Producer instance")
        return True
    except Exception as e:
        print(f"  ✗ Failed to create Producer: {e}")
        traceback.print_exc()
        return False


def test_consumer_creation():
    """Test that a Consumer can be instantiated"""
    print("\nTest 4: Create Consumer instance...")
    try:
        from confluent_kafka import Consumer
        # Create consumer with minimal config (won't connect)
        consumer = Consumer({
            'bootstrap.servers': 'localhost:9092',
            'group.id': 'test-group',
            'auto.offset.reset': 'earliest'
        })
        print("  ✓ Successfully created Consumer instance")
        consumer.close()
        return True
    except Exception as e:
        print(f"  ✗ Failed to create Consumer: {e}")
        traceback.print_exc()
        return False


def test_admin_client_creation():
    """Test that an AdminClient can be instantiated"""
    print("\nTest 5: Create AdminClient instance...")
    try:
        from confluent_kafka.admin import AdminClient
        # Create admin client with minimal config (won't connect)
        admin = AdminClient({'bootstrap.servers': 'localhost:9092'})
        print("  ✓ Successfully created AdminClient instance")
        return True
    except Exception as e:
        print(f"  ✗ Failed to create AdminClient: {e}")
        traceback.print_exc()
        return False


def test_error_codes():
    """Test that error codes are accessible"""
    print("\nTest 6: Access error codes...")
    try:
        from confluent_kafka import KafkaError
        # Check some common error codes
        errors = [
            ('_TIMED_OUT', KafkaError._TIMED_OUT),
            ('_PARTITION_EOF', KafkaError._PARTITION_EOF),
            ('_UNKNOWN_TOPIC', KafkaError._UNKNOWN_TOPIC),
        ]
        for name, code in errors:
            print(f"  ✓ KafkaError.{name} = {code}")
        return True
    except Exception as e:
        print(f"  ✗ Failed to access error codes: {e}")
        traceback.print_exc()
        return False


def test_serialization():
    """Test serialization utilities"""
    print("\nTest 7: Test serialization utilities...")
    try:
        from confluent_kafka.serialization import StringSerializer, StringDeserializer
        
        # Test string serialization
        serializer = StringSerializer('utf-8')
        test_string = "Hello z/OS Kafka!"
        serialized = serializer(test_string, None)
        print(f"  ✓ Serialized string: {serialized}")
        
        # Test string deserialization
        deserializer = StringDeserializer('utf-8')
        deserialized = deserializer(serialized, None)
        print(f"  ✓ Deserialized string: {deserialized}")
        
        if deserialized == test_string:
            print("  ✓ Serialization round-trip successful")
            return True
        else:
            print(f"  ✗ Serialization mismatch: expected '{test_string}', got '{deserialized}'")
            return False
    except Exception as e:
        print(f"  ✗ Failed serialization test: {e}")
        traceback.print_exc()
        return False


def test_message_creation():
    """Test Message object creation"""
    print("\nTest 8: Test Message object...")
    try:
        from confluent_kafka import Message
        # Message objects are typically created by the library, but we can check the class exists
        print(f"  ✓ Message class available: {Message}")
        return True
    except Exception as e:
        print(f"  ✗ Failed to access Message class: {e}")
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("=" * 70)
    print("confluent-kafka z/OS Validation Tests")
    print("=" * 70)
    
    tests = [
        test_import,
        test_librdkafka_version,
        test_producer_creation,
        test_consumer_creation,
        test_admin_client_creation,
        test_error_codes,
        test_serialization,
        test_message_creation,
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n✗ Test failed with unexpected error: {e}")
            traceback.print_exc()
            results.append(False)
    
    print("\n" + "=" * 70)
    print("Test Summary")
    print("=" * 70)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n✓ All tests passed!")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) failed")
        return 1


if __name__ == '__main__':
    sys.exit(main())

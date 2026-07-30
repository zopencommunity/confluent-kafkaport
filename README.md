[![Automatic version updates](https://github.com/zopencommunity/confluent-kafkaport/actions/workflows/bump.yml/badge.svg)](https://github.com/ZOSOpenTools/confluent-kafkaport/actions/workflows/bump.yml)

# confluent-kafka Port for z/OS

This is a z/OS port of the [confluent-kafka-python](https://github.com/confluentinc/confluent-kafka-python) library, which provides a Python client for Apache Kafka based on librdkafka.

# Installation and Usage

Use the zopen package manager ([QuickStart Guide](https://zopen.community/#/Guides/QuickStart)) to install:
```bash
zopen install confluent-kafka
```

# Building from Source

1. Clone the repository:
```bash
git clone https://github.com/zopencommunity/confluent-kafkaport.git
cd confluent-kafkaport
```
2. Build using zopen:
```bash
zopen build -vv
```

See the [zopen porting guide](https://zopen.community/#/Guides/Porting) for more details.

## Build Information

- **Version**: 2.14.0
- **Source**: GitHub repository (https://github.com/confluentinc/confluent-kafka-python.git)
- **Build System**: Python (with C extensions)
- **Dependencies**: check_python, librdkafka, zstd, lz4, openssl, curl, zlib, pytest

## Testing

### Upstream Test Suite

The GitHub repository includes a comprehensive pytest test suite in the `tests/` directory:
- **Unit tests** (`tests/test_*.py`): Do not require Kafka cluster
- **Integration tests** (`tests/integration/`): Require live Kafka cluster
- **Schema Registry tests**: Require Schema Registry instance

**Note**: Tests are currently skipped during build (`ZOPEN_CHECK="skip"`) because:
1. Integration tests require a live Kafka cluster
2. Unit tests can be run separately if needed

To run unit tests manually (no Kafka required):
```bash
cd confluent-kafka-python
pytest -v -s tests/test_*.py
```

### Validation Test

A comprehensive validation test script is provided that works without a Kafka cluster:

```bash
python test_confluent_kafka.py
```

This test validates:
- Version information
- Core class imports (Producer, Consumer, AdminClient, TopicPartition)
- Configuration and instantiation
- Error handling (KafkaError)
- Serialization/deserialization
- C extension loading (cimpl.cpython-312.so)
- Message structure validation

## Known Limitations

- Schema Registry requires cryptography package (Rust toolchain dependency)
- Integration tests require a live Kafka broker (not included in build environment)

# Documentation

See upstream: https://docs.confluent.io/platform/current/clients/confluent-kafka-python/html/index.html

# Troubleshooting

# Contributing
Contributions are welcome! Please follow the [zopen contribution guidelines](https://github.com/zopencommunity/meta/blob/main/CONTRIBUTING.md).

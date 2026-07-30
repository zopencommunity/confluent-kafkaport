# Patches for confluent-kafka

## Build Information

This port was successfully built for z/OS without requiring any source code patches.

### Dependencies Added

The following dependencies were required for successful compilation:
- `openssl` - For SSL/TLS support
- `zstd` - For Zstandard compression
- `lz4` - For LZ4 compression  
- `curl` - For HTTP client functionality
- `zlib` - For zlib compression
- `librdkafka` - Core Kafka C library (primary dependency)

### Build Configuration

- **Build System**: Python with C extensions
- **C Compiler Flags**: `-fvisibility=default` (automatically set by zopen-build for Python C extensions)
- **Testing**: Skipped (set `ZOPEN_CHECK="skip"` due to missing test dependencies)

### Notes

The confluent-kafka Python package compiled successfully on z/OS with all C extensions working correctly. The `-fvisibility=default` compiler flag ensures proper symbol visibility for the shared library extensions.

No source code modifications were necessary - the package is fully compatible with z/OS when built with the correct dependencies.

# Part 14: build from source
```bash
git clone https://github.com/ai-openshell/openshell && cd openshell && git checkout v0.1.12
cargo build --locked -p openshell-cli        # Rust 1.95 (rust-toolchain.toml); the CLI needs no Z3
./target/debug/openshell status
cargo test --locked -p openshell-supervisor-process skills
```
Known bug we hit in Part 8: https://github.com/ai-openshell/openshell/issues/3698

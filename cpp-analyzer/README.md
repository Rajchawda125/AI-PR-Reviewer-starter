# C++ analyzer

The backend currently runs lightweight pattern checks and optionally invokes `cppcheck` if it is installed and available on PATH. It does not compile or execute submitted code.

Next enhancement: add `clang-tidy` with a controlled compile database and per-repository configuration.

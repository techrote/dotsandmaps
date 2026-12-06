# Clean stock launcher check

Pin: Strata 004 3af38ea9635445c4e415fef8acd688859fd26649. With new isolated XDG data/cache/config directories and only the exact candidate save staged (SHA-256 320d8450be3fceca4837fb95298b022d270907adc50b41d997181d3c20014a6d), launched Godot 4.7.2 with real Linux OpenGL Compatibility (Mesa llvmpipe) using stock `--workbench`, no injected test script.

The stock app reached `SHARED_WORKBENCH_LAUNCH_READY` and `STRATA_WORKBENCH_LAUNCH_ADMITTED`: nonzero worker identity, generation 2, extent 2048×2048, STRATA disabled. This is **stock Workbench startup only**. Staging a named save does not make the default launcher select it. The named load and layer state in an ordinary clean-profile session are still open, as are two full routes from the exact candidate and Windows double-click.

Next: exercise the named Load Start path using the stock UI if available, or clearly distinguish a separate ordinary-path invocation witness from stock launch. No promotion or packaging claim from this check.

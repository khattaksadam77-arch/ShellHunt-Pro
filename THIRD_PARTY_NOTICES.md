# Third-Party Software Notices

ShellHunt-Pro project code is licensed under the MIT License. This file documents third-party components used by the optional desktop GUI and build process. The project MIT License does not replace or relicense these components.

## Runtime GUI dependency

| Component | How it is used | License information |
|---|---|---|
| PySide6 | Qt for Python desktop GUI bindings | Available under LGPLv3, GPLv3 and commercial licensing options; the applicable license depends on the selected Qt/PySide distribution and use. |
| PySide6-Essentials | Qt Essentials modules installed as a PySide6 dependency | Qt/PySide licensing terms apply; consult the installed package license files. |
| PySide6-Addons | Additional Qt modules installed as a PySide6 dependency | Qt/PySide licensing terms apply; consult the installed package license files. |
| shiboken6 | Binding generator/runtime support dependency | Qt for Python licensing terms apply; consult the installed package license files. |

The exact package versions are resolved by pip from `requirements-gui.txt` (PySide6 6.7 or newer, below 7). Always inspect the actual installed wheel metadata and included license files for the version being distributed.

## Build-only tools

| Component | Purpose | License |
|---|---|---|
| PyInstaller | Packages the Python desktop application into an executable | GPLv2 with a special exception allowing distribution of applications built with PyInstaller under the application's own license. |
| Inno Setup | Builds the Windows installer executable | See the Inno Setup license and terms for the version used. |
| pip-licenses | Reports Python distribution license metadata during audits | See the installed pip-licenses package metadata. |

Build tools are not intended to be bundled as runtime application components unless explicitly stated.

## Windows redistribution checklist

Before distributing a bundled Windows build:
1. Run the repository license audit and inspect all installed direct and transitive package metadata.
2. Preserve the license texts and notices shipped with PySide6, Qt libraries and shiboken6.
3. Review the applicable Qt LGPL/GPL/commercial obligations for the exact modules and distribution model.
4. If relying on LGPL terms, ensure the distribution method and relinking/replacement requirements are met; do not assume a one-file executable automatically satisfies them.
5. Include this notice and the ShellHunt MIT license in the installer.
6. Do not claim that all bundled Qt components are MIT licensed.

This notice is informational and is not legal advice. Package versions and license metadata can change; repeat the audit for each release.

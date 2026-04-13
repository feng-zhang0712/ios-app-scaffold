# __DISPLAY_NAME__

Generated from `ios-app-scaffold` on __SCAFFOLD_DATE__.

## Requirements

- Xcode 16+ (recommended)
- [XcodeGen](https://github.com/yonaskolb/XcodeGen) — regenerate the Xcode project after editing `project.yml`:

```bash
xcodegen generate
```

## Structure

- `Sources/App/Application` — composition root / DI container
- `Sources/App/Domain` — entities, repository contracts, use cases
- `Sources/App/Data` — repository implementations
- `Sources/App/Presentation` — ViewController + ViewModel (MVVM)
- `Sources/App/Supporting` — `AppDelegate`, `SceneDelegate`, `Info.plist`
- `Packages/DesignSystem` — semantic `UIColor`, spacing / radius (UIKit-first)
- `Packages/CoreKit` — logging and shared dependency interfaces

SwiftUI is not the default: add `UIHostingController` or SwiftUI screens only where you need them.

## Signing

Set your **Team** in Xcode if `DEVELOPMENT_TEAM` was left blank during scaffolding.

## File Header

This project defaults to no auto-inserted Xcode file header comments (configured via `IDETemplateMacros.plist`).
If you prefer concise headers, scaffold with `--file-header minimal`.

## Next steps

- Add feature modules under `Packages/` (Swift packages) and link them in `project.yml`
- Introduce a router / coordinator in the app target when navigation grows

---

Copyright __COPYRIGHT_YEAR__

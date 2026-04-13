# ios-app-scaffold

Opinionated **UIKit + MVVM + Clean Architecture + XcodeGen + local Swift packages** starter for new iOS apps. One command copies the template, substitutes identifiers, runs **XcodeGen**, and optionally initializes **git**.

## Prerequisites

- macOS with **Xcode 16+** (recommended)
- **Python 3** (system `python3` is fine)
- **[XcodeGen](https://github.com/yonaskolb/XcodeGen)** on your `PATH`  
  - Install: `brew install xcodegen`  
  - Or pass `--install-xcodegen` to let the tool try Homebrew for you.

## Publish And Install

Push to GitHub:

```bash
cd /Users/frank/Desktop/Workspace/ios-app-scaffold
git init
git add .
git commit -m "Initial scaffold"
gh repo create ios-app-scaffold --private --source . --remote origin --push
```

Install a global local command (auto-updates on each run):

```bash
cd /Users/frank/Desktop/Workspace/ios-app-scaffold
chmod +x install.sh uninstall.sh
./install.sh git@github.com:<your-user>/ios-app-scaffold.git ios-new
source ~/.zshrc
```

Now use from anywhere:

```bash
ios-new MyBankApp --bundle-id com.frank.mybankapp
```

Remove command + local scaffold cache:

```bash
./uninstall.sh
source ~/.zshrc
```

## Usage

From anywhere:

```bash
/Users/frank/Desktop/Workspace/ios-app-scaffold/bin/create_ios_app \
  MyBankApp \
  --bundle-id com.frank.mybankapp \
  --output ~/Projects
```

Interactive mode (prompts for product name and bundle id):

```bash
/Users/frank/Desktop/Workspace/ios-app-scaffold/bin/create_ios_app --output ~/Projects
```

Common options:

| Flag | Meaning |
|------|---------|
| `--display-name "My Bank"` | Home Screen name (default: spaced PascalCase of product) |
| `--min-ios 16.0` | Deployment target (`project.yml` + SPM platforms) |
| `--development-team ABCDE12345` | Sets `DEVELOPMENT_TEAM` in generated project |
| `--project-dir MyBank` | Folder name (default: product name) |
| `--no-git` | Skip `git init` / initial commit |
| `--open` | Open the `.xcodeproj` when finished |
| `--force` | Replace an existing destination folder |
| `--dry-run` | Print resolved values only |
| `--template /path` | Use another template tree |
| `--skip-xcodegen` | Expand the template only; run `xcodegen generate` yourself (offline / CI checkout) |
| `--file-header none|minimal` | Xcode new Swift file header style (default: `none`) |

Make the launcher executable once:

```bash
chmod +x /Users/frank/Desktop/Workspace/ios-app-scaffold/bin/create_ios_app \
 /Users/frank/Desktop/Workspace/ios-app-scaffold/bin/create_ios_app.py
```

## What you get

- **App target** — `MVVM + Clean` sample (`Application/Domain/Data/Presentation`) plus startup files in `Supporting` (`AppDelegate`, `SceneDelegate`, `Info.plist`) and asset catalog.
- **`Packages/DesignSystem`** — semantic `UIColor` palette + layout tokens (no SwiftUI dependency).
- **`Packages/CoreKit`** — `AppDependencies`, `AppLogging` (`Logger`).
- **`project.yml`** — XcodeGen definition; run `xcodegen generate` after editing targets or packages.
- **2-space indentation defaults** — `.editorconfig`, `.swift-format`, SwiftLint indentation rule, and Xcode Swift indentation settings in `project.yml`.
- **File header policy** — project-level `IDETemplateMacros.plist` is generated to disable default Xcode file headers (`--file-header minimal` to enable concise headers).

## Updating the template

Edit files under `template/`, then scaffold a throwaway app with `--dry-run` or into `/tmp` to verify. Keep placeholders in sync with `bin/create_ios_app.py` (`__PRODUCT_NAME__`, `__BUNDLE_ID__`, etc.).

## License

Use freely in your own projects; no warranty.

import UIKit

/// Semantic colors (light/dark aware). UIKit-first; for occasional SwiftUI, use `SwiftUI.Color(uiColor:)`.
public enum ColorPalette {
  public static let background = UIColor { traits in
    traits.userInterfaceStyle == .dark ? .systemBackground : .secondarySystemBackground
  }

  public static let groupedBackground = UIColor.systemGroupedBackground

  public static let labelPrimary = UIColor.label

  public static let labelSecondary = UIColor.secondaryLabel

  public static let accent = UIColor.tintColor

  public static let separator = UIColor.separator
}

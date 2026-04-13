import UIKit

/// Spacing, corner radius, and short UIKit animation defaults. SwiftUI can reuse raw `CGFloat` values.
public enum AppTheme {
  public enum Spacing {
    public static let xs: CGFloat = 4
    public static let sm: CGFloat = 8
    public static let md: CGFloat = 16
    public static let lg: CGFloat = 24
    public static let xl: CGFloat = 32
  }

  public enum Radius {
    public static let sm: CGFloat = 8
    public static let md: CGFloat = 12
    public static let lg: CGFloat = 16
  }

  public enum Animation {
    public static let standardDuration: TimeInterval = 0.2
    public static let standardCurve: UIView.AnimationOptions = .curveEaseInOut
  }
}

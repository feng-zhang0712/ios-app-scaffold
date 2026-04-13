import Foundation

/// Application-wide dependencies created at launch (Composition Root).
/// Replace `LiveAppDependencies` in the app target with mocks in tests/previews.
public protocol AppDependencies: Sendable {
  var log: AppLogging { get }
}

public struct LiveAppDependencies: AppDependencies {
  public let log: AppLogging

  public init(log: AppLogging = DefaultAppLog()) {
    self.log = log
  }
}

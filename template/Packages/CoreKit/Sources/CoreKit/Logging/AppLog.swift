import Foundation
import os

public protocol AppLogging: Sendable {
  func writeDebug(_ message: String, file: StaticString, function: StaticString, line: UInt)
  func writeInfo(_ message: String, file: StaticString, function: StaticString, line: UInt)
  func writeError(_ message: String, file: StaticString, function: StaticString, line: UInt)
}

public extension AppLogging {
  func debug(_ message: String, file: StaticString = #fileID, function: StaticString = #function, line: UInt = #line) {
    writeDebug(message, file: file, function: function, line: line)
  }

  func info(_ message: String, file: StaticString = #fileID, function: StaticString = #function, line: UInt = #line) {
    writeInfo(message, file: file, function: function, line: line)
  }

  func error(_ message: String, file: StaticString = #fileID, function: StaticString = #function, line: UInt = #line) {
    writeError(message, file: file, function: function, line: line)
  }
}

public struct DefaultAppLog: AppLogging {
  private let subsystem: String
  private let category: String

  public init(subsystem: String = Bundle.main.bundleIdentifier ?? "app", category: String = "default") {
    self.subsystem = subsystem
    self.category = category
  }

  public func writeDebug(_ message: String, file: StaticString, function: StaticString, line: UInt) {
    let logger = Logger(subsystem: subsystem, category: category)
    logger.debug("\(message, privacy: .public) — \(String(describing: file)):\(line) \(String(describing: function))")
  }

  public func writeInfo(_ message: String, file: StaticString, function: StaticString, line: UInt) {
    let logger = Logger(subsystem: subsystem, category: category)
    logger.info("\(message, privacy: .public) — \(String(describing: file)):\(line) \(String(describing: function))")
  }

  public func writeError(_ message: String, file: StaticString, function: StaticString, line: UInt) {
    let logger = Logger(subsystem: subsystem, category: category)
    logger.error("\(message, privacy: .public) — \(String(describing: file)):\(line) \(String(describing: function))")
  }
}

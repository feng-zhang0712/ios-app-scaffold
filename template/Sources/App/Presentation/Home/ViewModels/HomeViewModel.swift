import CoreKit
import Foundation

final class HomeViewModel {
  private let getWelcomeMessageUseCase: GetWelcomeMessageUseCase
  private let logger: AppLogging

  init(getWelcomeMessageUseCase: GetWelcomeMessageUseCase, logger: AppLogging) {
    self.getWelcomeMessageUseCase = getWelcomeMessageUseCase
    self.logger = logger
  }

  func load() -> WelcomeMessage {
    logger.info("Loading welcome message")
    return getWelcomeMessageUseCase.execute()
  }
}

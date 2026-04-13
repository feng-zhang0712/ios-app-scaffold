struct GetWelcomeMessageUseCase {
  private let repository: WelcomeMessageRepository

  init(repository: WelcomeMessageRepository) {
    self.repository = repository
  }

  func execute() -> WelcomeMessage {
    repository.fetchWelcomeMessage()
  }
}

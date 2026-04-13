struct DefaultWelcomeMessageRepository: WelcomeMessageRepository {
  func fetchWelcomeMessage() -> WelcomeMessage {
    WelcomeMessage(
      title: "__DISPLAY_NAME__",
      body: "UIKit + MVVM + Clean Architecture template is ready. Add your first feature under Presentation and Domain."
    )
  }
}

import CoreKit
import UIKit

final class AppContainer {
  private let dependencies: AppDependencies

  init(dependencies: AppDependencies = LiveAppDependencies()) {
    self.dependencies = dependencies
  }

  func makeHomeViewController() -> UIViewController {
    let repository = DefaultWelcomeMessageRepository()
    let useCase = GetWelcomeMessageUseCase(repository: repository)
    let viewModel = HomeViewModel(getWelcomeMessageUseCase: useCase, logger: dependencies.log)
    return HomeViewController(viewModel: viewModel)
  }
}

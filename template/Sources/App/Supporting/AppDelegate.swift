import CoreKit
import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
  let dependencies: AppDependencies = LiveAppDependencies()
  lazy var appContainer = AppContainer(dependencies: dependencies)

  func application(
    _ application: UIApplication,
    configurationForConnecting connectingSceneSession: UISceneSession,
    options: UIScene.ConnectionOptions
  ) -> UISceneConfiguration {
    let configuration = UISceneConfiguration(name: "Default Configuration", sessionRole: connectingSceneSession.role)
    configuration.delegateClass = SceneDelegate.self
    return configuration
  }
}

import CoreKit
import UIKit

final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
  var window: UIWindow?

  func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
    guard
      let appDelegate = UIApplication.shared.delegate as? AppDelegate,
      let windowScene = scene as? UIWindowScene
    else { return }

    appDelegate.dependencies.log.info("Scene connecting")

    let window = UIWindow(windowScene: windowScene)
    window.rootViewController = UINavigationController(rootViewController: appDelegate.appContainer.makeHomeViewController())
    window.makeKeyAndVisible()
    self.window = window
  }
}

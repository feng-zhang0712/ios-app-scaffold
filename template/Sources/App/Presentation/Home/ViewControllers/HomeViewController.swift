import DesignSystem
import UIKit

final class HomeViewController: UIViewController {
  private let viewModel: HomeViewModel

  private let titleLabel: UILabel = {
    let label = UILabel()
    label.font = UIFont.preferredFont(forTextStyle: .largeTitle)
    label.textColor = ColorPalette.labelPrimary
    label.numberOfLines = 0
    label.translatesAutoresizingMaskIntoConstraints = false
    return label
  }()

  private let bodyLabel: UILabel = {
    let label = UILabel()
    label.font = UIFont.preferredFont(forTextStyle: .body)
    label.textColor = ColorPalette.labelSecondary
    label.numberOfLines = 0
    label.translatesAutoresizingMaskIntoConstraints = false
    return label
  }()

  init(viewModel: HomeViewModel) {
    self.viewModel = viewModel
    super.init(nibName: nil, bundle: nil)
  }

  @available(*, unavailable)
  required init?(coder: NSCoder) {
    fatalError("init(coder:) has not been implemented")
  }

  override func viewDidLoad() {
    super.viewDidLoad()
    view.backgroundColor = ColorPalette.background
    setupUI()
    render(viewModel.load())
  }

  private func setupUI() {
    view.addSubview(titleLabel)
    view.addSubview(bodyLabel)

    let guide = view.layoutMarginsGuide
    NSLayoutConstraint.activate([
      titleLabel.topAnchor.constraint(equalTo: guide.topAnchor, constant: AppTheme.Spacing.lg),
      titleLabel.leadingAnchor.constraint(equalTo: guide.leadingAnchor),
      titleLabel.trailingAnchor.constraint(equalTo: guide.trailingAnchor),
      bodyLabel.topAnchor.constraint(equalTo: titleLabel.bottomAnchor, constant: AppTheme.Spacing.md),
      bodyLabel.leadingAnchor.constraint(equalTo: guide.leadingAnchor),
      bodyLabel.trailingAnchor.constraint(equalTo: guide.trailingAnchor),
    ])
  }

  private func render(_ message: WelcomeMessage) {
    titleLabel.text = message.title
    bodyLabel.text = message.body
  }
}

// swift-tools-version: 5.10
import PackageDescription

let package = Package(
  name: "CoreKit",
  platforms: [.iOS(.v__MIN_IOS_MAJOR__)],
  products: [
    .library(name: "CoreKit", targets: ["CoreKit"]),
  ],
  targets: [
    .target(name: "CoreKit"),
  ]
)

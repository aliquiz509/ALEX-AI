[app]

title = ALEX AI

package.name = assistant
package.domain = com.alexai

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = tests,.git,.buildozer,bin,__pycache__

version = 0.2.0

requirements = python3,kivy
# Si nécessaire uniquement : décommentez ou testez charset-normalizer==2.1.1

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.ndk_api = 24
android.ndk = 27c
android.build_tools_version = 35.0.0
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True
android.archs = arm64-v8a

android.accept_sdk_license = True
android.allow_backup = True

[buildozer]

log_level = 2
warn_on_root = 1

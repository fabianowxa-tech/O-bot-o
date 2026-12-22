
[app]

title = Botão
package.name = botao
package.domain = org.meuapp

source.dir = .
source.include_exts = py,mp3

version = 1.0

requirements = python3,kivy

p4a.branch = develop

orientation = portrait
fullscreen = 1

android.archs = arm64-v8a
android.api = 36
android.ndk = 28c
android.skip_update = False
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1

# Публікація GitHub Release

Репозиторій уже створений. Для оформлення Beta 1.0 як офіційного GitHub pre-release потрібен GitHub CLI (gh) або вебінтерфейс GitHub.

```sh
gh release create v1.0.0-beta.1 --repo KADIM-1488-AB3/FNIRSI-HS-02A-Ukrainian-Firmware --title "Beta 1.0" --prerelease --target main --notes-file RELEASE_NOTES.md
```

Виконайте команду з локальної копії репозиторію після авторизації `gh auth login`. Або відкрийте Releases → Draft a new release, створіть тег `v1.0.0-beta.1` для main, зазначте назву Beta 1.0, скопіюйте RELEASE_NOTES.md і позначте Set as a pre-release.

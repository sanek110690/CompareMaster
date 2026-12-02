# Ключи подписи

`.jks` файлы для подписи релизных APK/AAB. На каждый flavor — свой ключ.

## Файлы

| Flavor | Файл | Сертификат |
|---|---|---|
| classic | `quiz_master_classic.jks` | O=AbvSoft, CN=Alex Butko |
| animals | `quiz_master_animals.jks` | O=AbvSoft, CN=Alex Butko |
| famous | `quiz_master_famous.jks` | O=AbvSoft, CN=Alex Butko |
| inventions | `quiz_master_inventions.jks` | O=AbvSoft, CN=Alex Butko |
| movies | `quiz_master_movies.jks` | O=AbvSoft, CN=Alex Butko |
| music | `quiz_master_music.jks` | O=AbvSoft, CN=Alex Butko |

## Пароли

Хранятся в **`app/keystore.properties`** (создан, `.gitignore` — не коммитится):

```
storePassword=...
keyPassword=...
keyAlias=key0

classic.storeFile=quiz_master_classic.jks
animals.storeFile=quiz_master_animals.jks
famous.storeFile=quiz_master_famous.jks
inventions.storeFile=quiz_master_inventions.jks
movies.storeFile=quiz_master_movies.jks
music.storeFile=quiz_master_music.jks
```

## Сборка

```bash
.\gradlew.bat :app:assembleClassicRelease      # APK
.\gradlew.bat :app:bundleClassicRelease         # AAB
```

Флаг `-PassetsValidation=off` отключает проверку контента (если не нужна).

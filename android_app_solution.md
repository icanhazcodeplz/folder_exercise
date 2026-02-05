## File List

- AndroidManifest.xml
- ApiClient.java
- build.gradle
- DatabaseBackup.java
- DatabaseHelper.java
- DatabaseHelperTest.java
- DetailActivity.java
- Item.java
- ItemAdapter.java
- ItemTest.java
- LICENSE
- MainActivity.java
- MainActivityTest.java
- README.md
- settings.gradle
- SettingsActivity.java
- Utils.java
- activity_main.xml
- activity_settings.xml
- strings.xml
- styles.xml

## Solution - Typical Android Project Structure

```
MyApp/
├── README.md
├── LICENSE
├── build.gradle
├── settings.gradle
├── app/
│   ├── build.gradle
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml
│       │   ├── java/
│       │   │   └── com/example/myapp/
│       │   │       ├── MainActivity.java
│       │   │       ├── DetailActivity.java
│       │   │       ├── SettingsActivity.java
│       │   │       ├── adapters/
│       │   │       │   └── ItemAdapter.java
│       │   │       ├── data/
│       │   │       │   ├── DatabaseBackup.java
│       │   │       │   └── DatabaseHelper.java
│       │   │       ├── models/
│       │   │       │   └── Item.java
│       │   │       ├── network/
│       │   │       │   └── ApiClient.java
│       │   │       └── utils/
│       │   │           └── Utils.java
│       │   └── res/
│       │       ├── layout/
│       │       │   ├── activity_main.xml
│       │       │   └── activity_settings.xml
│       │       └── values/
│       │           ├── strings.xml
│       │           └── styles.xml
│       └── test/
│           └── java/
│               └── com/example/myapp/
│                   ├── MainActivityTest.java
│                   ├── DatabaseHelperTest.java
│                   └── ItemTest.java
```

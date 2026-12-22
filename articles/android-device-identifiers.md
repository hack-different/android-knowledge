# Finding an Android device by codename

Search for [panther](https://hackdiffe.rent/knowledge.html?q=panther). Google lists Pixel 7 as the marketing name and panther as the device identifier. The distinction matters when a source tree uses one and a product page uses the other.

## Match a variant

Start with the brand and marketing name. Compare the model column before assuming two results describe the same hardware. The [Google Play device list](https://storage.googleapis.com/play_public/supported_devices.csv) keeps separate rows for regional variants.

For an operating system release, look up the build ID in the [Android Open Source Project tables](https://source.android.com/docs/setup/reference/build-numbers). A device codename by itself cannot tell you which release is installed.

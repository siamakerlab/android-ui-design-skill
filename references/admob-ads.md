# AdMob Ads

Use this reference whenever adding, reviewing, or fixing AdMob in an Android app. The goal is to implement ads once with correct SDK setup, measured layout ownership, adaptive banner sizing, lifecycle cleanup, test IDs, and foldable-safe interstitial display checks.

## Contents

- Official Basis
- Non-Negotiable Rules
- Setup Checklist
- Bottom Adaptive Banner
- Compose Banner Pattern
- XML/View Banner Pattern
- Interstitial Ads
- Foldable And Large-Screen Gate
- Placement Rules
- Verification Matrix
- Anti-Patterns

## Official Basis

The implementation model follows the official Google Mobile Ads SDK for Android docs:

- SDK setup: `https://developers.google.com/admob/android/quick-start`
- Banner ads: `https://developers.google.com/admob/android/banner`
- Interstitial ads: `https://developers.google.com/admob/android/interstitial`
- Test ads: `https://developers.google.com/admob/android/test-ads`

Before implementing in a real project, check the installed Google Mobile Ads SDK version and verify API names against the current official docs. As of the checked docs, `com.google.android.gms:play-services-ads:25.4.0` is shown, large anchored adaptive banners use `AdSize.getLargeAnchoredAdaptiveBannerAdSize(context, widthDp)`, and SDK calls should be made on the main thread unless the official setup doc explicitly shows background initialization.

## Non-Negotiable Rules

- MUST use Google test ad unit IDs during development and automated testing.
- MUST replace test IDs with real AdMob IDs only for release configuration.
- MUST add the AdMob app ID manifest metadata exactly once.
- MUST initialize `MobileAds` once at app launch after required consent/request flags are handled.
- MUST size anchored bottom banners from the actual available container width in dp.
- MUST place a persistent banner inside the measured bottom stack, not as an overlay.
- MUST collapse the banner slot when ads are disabled, fail to load, or are not available.
- MUST destroy `AdView` when the screen/view is disposed.
- MUST set `FullScreenContentCallback` before showing an interstitial.
- MUST check the current window/display size immediately before showing an interstitial, because foldable posture, split-screen, orientation, and multi-window state can change after load.
- NEVER hard-code `50dp` as the adaptive banner height.
- NEVER show interstitial ads during typing, scrolling, critical input, app launch, back navigation, or repeated route changes.

## Setup Checklist

Use the project version catalog or Gradle convention if present. Do not invent a second dependency path.

```kotlin
// build.gradle.kts
dependencies {
    implementation("com.google.android.gms:play-services-ads:<current-official-version>")
}
```

```xml
<!-- AndroidManifest.xml -->
<application>
    <meta-data
        android:name="com.google.android.gms.ads.APPLICATION_ID"
        android:value="@string/admob_app_id" />
</application>
```

```xml
<!-- values/strings.xml for debug/test builds -->
<string name="admob_app_id">ca-app-pub-3940256099942544~3347511713</string>
```

Initialize once. If the app has a consent flow, run consent and request-flag setup before loading ads.

```kotlin
class App : Application() {
    override fun onCreate() {
        super.onCreate()
        CoroutineScope(SupervisorJob() + Dispatchers.IO).launch {
            MobileAds.initialize(this@App) {}
        }
    }
}
```

Use build variants or remote config for ad enablement and IDs:

```kotlin
object AdMobIds {
    const val TEST_BANNER = "ca-app-pub-3940256099942544/9214589741"
    const val TEST_INTERSTITIAL = "ca-app-pub-3940256099942544/1033173712"
}
```

## Bottom Adaptive Banner

Use a large anchored adaptive banner for a persistent bottom banner in non-scrolling app chrome. It should be measured as part of the bottom surface:

```text
Scrollable content
Sticky action or input, if any
AdMob adaptive banner, if visible
Bottom navigation, if any
System navigation inset
```

For a banner inside scroll content, use inline adaptive banners instead of anchored banners. Do not use anchored banners as lazy-list items.

The banner width must be the real available width of its container:

- Use the bottom bar/container width, not raw physical display width.
- Recreate or reload the banner when the usable width class changes meaningfully.
- On tablets/foldables, constrain the ad container to the content pane width if the app uses a pane layout.
- If bottom navigation exists, keep the banner and navigation in one measured bottom bar container so `Scaffold` content padding accounts for both.

## Compose Banner Pattern

This pattern keeps the banner inside a measured `Scaffold.bottomBar`, calculates adaptive size from container width, collapses on failure, and destroys resources.

```kotlin
@Composable
fun AdMobBottomBanner(
    adUnitId: String,
    adsEnabled: Boolean,
    modifier: Modifier = Modifier,
) {
    if (!adsEnabled) return

    val context = LocalContext.current
    var failed by remember(adUnitId) { mutableStateOf(false) }

    BoxWithConstraints(modifier.fillMaxWidth()) {
        if (!failed) {
            val widthDp = maxWidth.value
                .roundToInt()
                .coerceAtLeast(320)

            val adView = remember(adUnitId, widthDp) {
                AdView(context).apply {
                    this.adUnitId = adUnitId
                    setAdSize(AdSize.getLargeAnchoredAdaptiveBannerAdSize(context, widthDp))
                    adListener = object : AdListener() {
                        override fun onAdFailedToLoad(error: LoadAdError) {
                            failed = true
                        }
                    }
                    loadAd(AdRequest.Builder().build())
                }
            }

            DisposableEffect(adView) {
                onDispose { adView.destroy() }
            }

            AndroidView(
                factory = { adView },
                modifier = Modifier.fillMaxWidth()
            )
        }
    }
}
```

Use it in the bottom stack, not as an overlay:

```kotlin
Scaffold(
    bottomBar = {
        Column(Modifier.fillMaxWidth()) {
            AdMobBottomBanner(
                adUnitId = if (BuildConfig.DEBUG) AdMobIds.TEST_BANNER else BuildConfig.ADMOB_BANNER_ID,
                adsEnabled = uiState.adsEnabled,
            )
            NavigationBar {
                // project navigation items
            }
        }
    }
) { innerPadding ->
    LazyColumn(
        modifier = Modifier
            .fillMaxSize()
            .padding(innerPadding),
    ) {
        // content
    }
}
```

If the screen has a chat input or sticky CTA, define which element is above the banner before coding. Do not add independent `navigationBarsPadding()` to each child.

## XML/View Banner Pattern

Use a real container and set size before loading:

```xml
<FrameLayout
    android:id="@+id/ad_view_container"
    android:layout_width="match_parent"
    android:layout_height="wrap_content" />
```

```kotlin
fun loadBottomBanner(container: FrameLayout, adUnitId: String) {
    val context = container.context
    val widthDp = (container.width / context.resources.displayMetrics.density)
        .roundToInt()
        .coerceAtLeast(320)

    val adView = AdView(context).apply {
        this.adUnitId = adUnitId
        setAdSize(AdSize.getLargeAnchoredAdaptiveBannerAdSize(context, widthDp))
        adListener = object : AdListener() {
            override fun onAdFailedToLoad(error: LoadAdError) {
                container.removeAllViews()
                container.isVisible = false
            }
        }
    }

    container.removeAllViews()
    container.isVisible = true
    container.addView(adView)
    adView.loadAd(AdRequest.Builder().build())
}
```

Call this after layout when `container.width > 0`; otherwise wait for pre-draw/layout. Destroy the `AdView` from `onDestroyView()` or the matching lifecycle owner.

## Interstitial Ads

Interstitials are full-screen ads. Load ahead of natural breaks, then show only at a valid transition point. Do not block the user waiting for an ad to load.

```kotlin
class InterstitialAdController(
    private val adUnitId: String,
) {
    private var interstitialAd: InterstitialAd? = null
    private var isLoading = false
    private var loadedAtMs = 0L

    fun load(activity: Activity) {
        if (isLoading || interstitialAd != null) return
        isLoading = true

        InterstitialAd.load(
            activity,
            adUnitId,
            AdRequest.Builder().build(),
            object : InterstitialAdLoadCallback() {
                override fun onAdLoaded(ad: InterstitialAd) {
                    interstitialAd = ad
                    loadedAtMs = SystemClock.elapsedRealtime()
                    isLoading = false
                }

                override fun onAdFailedToLoad(error: LoadAdError) {
                    interstitialAd = null
                    isLoading = false
                }
            }
        )
    }

    fun showIfReady(activity: Activity, placement: InterstitialPlacement): Boolean {
        val ad = interstitialAd ?: return false
        if (SystemClock.elapsedRealtime() - loadedAtMs > 55.minutes.inWholeMilliseconds) {
            interstitialAd = null
            load(activity)
            return false
        }

        val window = activity.currentAdWindowInfo()
        if (!placement.canShowFor(window)) return false

        ad.fullScreenContentCallback = object : FullScreenContentCallback() {
            override fun onAdDismissedFullScreenContent() {
                interstitialAd = null
                load(activity)
            }

            override fun onAdFailedToShowFullScreenContent(error: AdError) {
                interstitialAd = null
                load(activity)
            }

            override fun onAdShowedFullScreenContent() {
                interstitialAd = null
            }
        }

        ad.show(activity)
        return true
    }
}
```

Use `kotlin.time.Duration.Companion.minutes` or replace the expiration check with a millisecond constant. Google notes that preloaded ads expire after an hour; using 55 minutes avoids showing stale ads near the boundary.

## Foldable And Large-Screen Gate

Check current window size immediately before `show()`, not only when the ad was loaded. Foldables can change from folded phone width to expanded tablet width; split-screen can shrink the app; rotation can change height. The show gate must use current metrics.

```kotlin
data class AdWindowInfo(
    val widthDp: Int,
    val heightDp: Int,
    val isCompactWidth: Boolean,
    val isMediumOrExpandedWidth: Boolean,
    val isShortHeight: Boolean,
)

fun Activity.currentAdWindowInfo(): AdWindowInfo {
    val density = resources.displayMetrics.density
    val bounds = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
        windowManager.currentWindowMetrics.bounds
    } else {
        @Suppress("DEPRECATION")
        Rect().also { windowManager.defaultDisplay.getRectSize(it) }
    }
    val widthDp = (bounds.width() / density).roundToInt()
    val heightDp = (bounds.height() / density).roundToInt()
    return AdWindowInfo(
        widthDp = widthDp,
        heightDp = heightDp,
        isCompactWidth = widthDp < 600,
        isMediumOrExpandedWidth = widthDp >= 600,
        isShortHeight = heightDp < 480,
    )
}

data class InterstitialPlacement(
    val name: String,
    val allowLargeScreens: Boolean = false,
    val requiresNaturalBreak: Boolean = true,
) {
    fun canShowFor(window: AdWindowInfo): Boolean {
        if (window.isShortHeight) return false
        if (window.isMediumOrExpandedWidth && !allowLargeScreens) return false
        return true
    }
}
```

Default policy:

- Compact phone width: interstitial may show at a real completion/transition point.
- Medium or expanded width, tablet, foldable-open, desktop mode, or split multi-pane UI: skip unless the product explicitly approves that placement.
- Short-height windows: skip.
- If a foldable has visible two-pane content, prefer banner/native/rewarded placements over interstitial interruption.

## Placement Rules

Allowed:

- After the user completes a task.
- Between game levels.
- After a save/export/share flow completes.
- Between clearly separate content sessions.

Avoid:

- App launch, splash, onboarding step, or first screen.
- Back press, home navigation, tab switch, bottom navigation tap, drawer open, or route change.
- While keyboard/IME is open.
- While a chat input, payment, form, permission, auth, or destructive action is active.
- More than once per short session or in rapid succession.

## Verification Matrix

Static/code checks:

- App ID metadata exists exactly once.
- Debug builds use test app/ad unit IDs.
- Release IDs are not hard-coded into previews/tests.
- `MobileAds.initialize()` is called once.
- Banner width comes from measured container width.
- Banner is in the bottom stack and collapses on failure/disable.
- `AdView.destroy()` is called.
- Interstitial uses load callback, full-screen callback, one-shot nulling, and reload after dismissal/failure.
- Interstitial checks current window size immediately before `show()`.

Visual checks require user approval before launching emulator/device or capturing screenshots:

- Gesture navigation with banner visible.
- Three-button navigation with banner visible.
- Bottom navigation plus banner.
- Banner failed/disabled state with no phantom gap.
- Rotation.
- Foldable folded and unfolded, if available.
- Keyboard open on screens that also have ads.

## Anti-Patterns

- Overlaying `AdView` on top of content with `Box(Alignment.BottomCenter)` while content padding ignores it.
- Hard-coding `50.dp` or `90.dp` for adaptive banner height.
- Using production ad unit IDs in debug builds.
- Loading a new banner on every recomposition.
- Keeping a permanent ad spacer after ad load failure.
- Showing an interstitial because a route changed, not because a task naturally ended.
- Showing an interstitial on a foldable/tablet without checking the current window size immediately before show.
- Reusing an interstitial after it has been shown.

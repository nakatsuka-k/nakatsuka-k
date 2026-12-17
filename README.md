<img src="assets/banner.png" alt="nakatsuka-k — one picture -> something that moves" width="100%">

I make tools that turn a single illustration into something that moves, and I run the production stack behind an illustration platform.

### Projects

- **[Mabataki](https://github.com/nakatsuka-k/mabataki)**: one illustration → a rigged, streamable VTuber model. Desktop app (macOS / Windows). Layer split, rigid-part rig, MediaPipe tracking, PSD round-trip. [Download →](https://mabataki-bps.pages.dev)
- **[Liven](https://github.com/nakatsuka-k/liven)**: the same idea, but in the browser with nothing to install. Native transparent layers, hair physics, OBS stage window. [Try it →](https://liven-app.pages.dev)
- **[remotion-voicevox-engine-less](https://github.com/nakatsuka-k/remotion-voicevox-engine-less)**: a Remotion + VOICEVOX dialogue-video template that runs against a remote engine, so all you need locally is Node.js.

### In production

I build and run [Aipictors](https://www.aipictors.com), an illustration-sharing and image-generation platform. The stack is Cloudflare Workers / D1 / R2, serverless GPU workers on RunPod, payments, plus web and iOS clients.

`TypeScript` `React` `Vue` `Hono` `Cloudflare Workers` `Electron` `Python` `Swift`

<sub>Avatar and banner are drawn in code: <a href="assets/jito.py">jito.py</a>, 64×64 px.</sub>

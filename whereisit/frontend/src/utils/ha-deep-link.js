// Opens the box (or unit) named in the Home Assistant URL.
//
// Home Assistant always loads an embedded app at its root, so a link such as
// /local_whereisit/box/<id> would only show the home page. It does tell the app
// which sub-path was opened, once the app subscribes to its properties.

export function deepLinkPath(routePath) {
  const match = /^\/(box|unit)\/([A-Za-z0-9_-]+)\/?$/.exec(routePath || '');
  return match ? `/${match[1]}/${match[2]}` : null;
}

export function listenForDeepLinks(openPath) {
  if (window.parent === window) return; // Not embedded in Home Assistant

  window.addEventListener('message', (event) => {
    if (event.source !== window.parent || event.origin !== window.location.origin) return;
    if (event.data?.type !== 'home-assistant/properties') return;

    const { route } = event.data;
    const path = deepLinkPath(route?.path);
    if (!path) return;

    openPath(path);

    // Clear the sub-path from the Home Assistant URL. Otherwise scanning the
    // same label again would not count as a change, and rotating the phone
    // would jump back to this box.
    window.parent.postMessage(
      { type: 'home-assistant/navigate', path: route.prefix, options: { replace: true } },
      window.location.origin
    );
  });

  window.parent.postMessage(
    { type: 'home-assistant/subscribe-properties' },
    window.location.origin
  );
}

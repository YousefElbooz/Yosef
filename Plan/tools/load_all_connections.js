// Paste into the DevTools Console on https://www.linkedin.com/mynetwork/invite-connect/connections/
// Clicks "Load more" until every connection is loaded, then tells you to save the page.
// To stop early, run:  window.stopLoading = true
(async () => {
  window.stopLoading = false;
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const cards = () => document.querySelectorAll('[componentkey^="ConnectionCard_"]');
  // textContent, not innerText: innerText is empty for parts of the page LinkedIn hasn't painted yet
  const findButton = () =>
    [...document.querySelectorAll("button")].find((b) => /^\s*(load|show) more/i.test(b.textContent));
  // the list scrolls inside its own panel, so bring the last card into view instead of scrolling the window
  const scrollToEnd = () => {
    const all = cards();
    if (all.length) all[all.length - 1].scrollIntoView({ block: "end" });
  };

  let misses = 0, last = cards().length, stuck = 0;
  console.log(`Starting with ${last} connections loaded...`);
  while (!window.stopLoading) {
    scrollToEnd();
    await sleep(1000);
    const btn = findButton();
    if (btn) {
      misses = 0;
      btn.scrollIntoView({ block: "center" });
      btn.click();
    } else if (++misses >= 5) {
      break; // no button and nothing new for a while: the list is finished
    }
    await sleep(2000 + Math.random() * 2000); // 2-4s, gentle on LinkedIn
    const now = cards().length;
    stuck = now === last ? stuck + 1 : 0;
    if (stuck >= 6) {
      console.warn("Nothing new after 6 tries. LinkedIn may be throttling. Wait a minute and paste the script again.");
      break;
    }
    if (now !== last) console.log(`Loaded ${now} connections...`);
    last = now;
  }
  console.log(`%cDone: ${cards().length} connections loaded. Now press Ctrl+S and choose "Webpage, Complete".`,
    "color: green; font-weight: bold");
})();

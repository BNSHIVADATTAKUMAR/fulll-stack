const pkg = require('yahoo-finance2');
const yf = pkg.default || pkg;

async function test() {
    try {
        console.log("Fetching Page 1 (Count 2)...");
        // Page 1
        const res1 = await yf.screener({ scrIds: 'most_actives', count: 2, region: 'US' }, { validateResult: false });
        const symbols1 = res1.quotes.map(q => q.symbol);
        console.log("Page 1:", symbols1);

        console.log("Fetching Page 2 (Count 2, Offset?)...");
        // Attempt 1: 'offset'
        // In JS we don't need 'as any', just pass the object.
        const res2 = await yf.screener({ scrIds: 'most_actives', count: 2, region: 'US', offset: 2 }, { validateResult: false });
        const symbols2 = res2.quotes.map(q => q.symbol);
        console.log("Page 2 (offset=2):", symbols2);

        // Attempt 2: 'start'
        // If offset fails (returns same as page 1), try start.
        if (JSON.stringify(symbols1) === JSON.stringify(symbols2)) {
            console.log("Offset didn't work (returned same results). Trying start...");
            const res3 = await yf.screener({ scrIds: 'most_actives', count: 2, region: 'US', start: 2 }, { validateResult: false });
            const symbols3 = res3.quotes.map(q => q.symbol);
            console.log("Page 2 (start=2):", symbols3);
        } else {
            console.log("Offset worked!");
        }

    } catch (e) {
        console.log("Error:", e.message);
    }
}
test();

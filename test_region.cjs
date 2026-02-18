const yf = require('yahoo-finance2').default;

async function test() {
    try {
        console.log("Testing Default (US)...");
        const res = await yf.screener({ scrIds: 'day_gainers', count: 1 });
        if (res && res.quotes && res.quotes.length > 0) {
            console.log("Default success:", res.quotes[0].symbol, res.quotes[0].shortName);
        } else {
            console.log("Default returned no results");
        }

        console.log("Testing Region: IN...");
        const resIn = await yf.screener({ scrIds: 'day_gainers', region: 'IN', count: 1 });
        if (resIn && resIn.quotes && resIn.quotes.length > 0) {
            console.log("India success:", resIn.quotes[0].symbol, resIn.quotes[0].shortName);
        } else {
            console.log("India returned no results");
        }

        console.log("Testing Region: AU...");
        const resAu = await yf.screener({ scrIds: 'day_gainers', region: 'AU', count: 1 });
        if (resAu && resAu.quotes && resAu.quotes.length > 0) {
            console.log("Australia success:", resAu.quotes[0].symbol, resAu.quotes[0].shortName);
        } else {
            console.log("Australia returned no results");
        }

    } catch (e) {
        console.error("Error:", e.message);
    }
}
test();

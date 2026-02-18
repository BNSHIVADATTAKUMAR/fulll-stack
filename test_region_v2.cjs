const pkg = require('yahoo-finance2');
console.log('Type of pkg:', typeof pkg);
console.log('Keys of pkg:', Object.keys(pkg));
if (pkg.default) console.log('Keys of pkg.default:', Object.keys(pkg.default));

const yf = pkg.default || pkg;

async function test() {
    try {
        console.log("Testing Default...");
        // Ensure strictly serial execution to avoid rate limits or race conditions in test
        const res = await yf.screener({ scrIds: 'day_gainers', count: 1 });
        console.log("Default success:", res.quotes && res.quotes[0] ? res.quotes[0].symbol : 'No results');

        console.log("Testing IN...");
        const resIn = await yf.screener({ scrIds: 'day_gainers', region: 'IN', count: 1 });
        console.log("India success:", resIn.quotes && resIn.quotes[0] ? resIn.quotes[0].symbol : 'No results');

        console.log("Testing AU...");
        const resAu = await yf.screener({ scrIds: 'day_gainers', region: 'AU', count: 1 });
        console.log("Australia success:", resAu.quotes && resAu.quotes[0] ? resAu.quotes[0].symbol : 'No results');

    } catch (e) {
        console.log("Error:", e.message);
    }
}
test();

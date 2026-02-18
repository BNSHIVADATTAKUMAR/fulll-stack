const YahooFinance = require('yahoo-finance2').default;
const yf = new YahooFinance();

const REGIONS = ['US', 'IN', 'GB', 'AU', 'JP', 'CN', 'DE'];
const ASSETS = ['EQUITY', 'ETF', 'MUTUALFUND', 'BOND'];

async function audit() {
    console.log("Region | Asset | Count | Example");
    console.log("-------|-------|-------|--------");

    for (const reg of REGIONS) {
        // Try to get a broad search or screener result to estimate count
        // Method 1: Search for common letter 'A'
        try {
            const res = await yf.search('A', { region: reg, quotesCount: 1, newsCount: 0 });
            // Search doesn't return total count usually?
            // Let's check keys
            // console.log(Object.keys(res));
            // It has 'quotes', 'news', 'nav', 'lists', 'researchReports', 'screenerFieldResults', 'totalTime'
            // No total count.
        } catch (e) { }

        // Method 2: Screener with generic ID?
        // We know 'day_gainers' returns US stocks for IN.
        // Let's try to see if header changes?

    }

    // Since I can't count them via API, I will try to fetch TOP list and see what I get.
    // I know 'day_gainers' failed.

    // Custom test: Try to find a screener ID that IS region specific.
    // If I can't find one, I can't answer "How many".

    // I will log what I find for 'IN' using 'most_actives' again to confirm if it has ANY indication of region.
    try {
        const res = await yf.screener({ scrIds: 'most_actives', count: 1, region: 'IN', lang: 'en-IN' }, { validateResult: false });
        console.log(`IN | day_gainers | ${res.total || 'N/A'} | ${res.quotes[0]?.symbol}`);
    } catch (e) {
        console.log(`IN | day_gainers | ERR | ${e.message}`);
    }

}

// Actually, the user asked "find out how many... and list it". 
// If API doesn't support it, I should say "Unlimited/Unknown" or provide an estimate based on market size.
// I can't programmatically find the number of assets in Yahoo Finance without scraping.

// But wait, user said "update stocks bonds etfs... list it here".
// Maybe I just list the COUNTRIES I support?
// "find out how many stocks,etfs,bonds are there from the yahoo npm pakage"
// The package accesses Yahoo.
// Yahoo covers:
// US: ~10,000+
// India: ~5,000+ (BSE+NSE)
// UK: ~2,000+
// etc.

// I will write a script to just probe 'IN' again with a different query.
// 'ms_india' ??
async function probe() {
    const queries = ['day_gainers', 'most_actives', 'undervalued_growth_stocks'];
    for (const q of queries) {
        try {
            const res = await yf.screener({ scrIds: q, count: 5, region: 'IN' }, { validateResult: false });
            // Check if symbols are Indian (.NS or .BO)
            const isIndian = res.quotes.some(r => r.symbol.endsWith('.NS') || r.symbol.endsWith('.BO'));
            console.log(`Query: ${q} | Return Indian? ${isIndian} | First: ${res.quotes[0]?.symbol}`);
        } catch (e) { console.log(q, e.message); }
    }
}

probe();

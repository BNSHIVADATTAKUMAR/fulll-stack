const YahooFinance = require('yahoo-finance2').default;

const yf = new YahooFinance();

async function testLang() {
    try {
        console.log("Fetching day_gainers for region: IN with lang: en-IN");
        const res = await yf.screener({
            scrIds: 'day_gainers',
            count: 5,
            region: 'IN',
            lang: 'en-IN'
        }, { validateResult: false });

        console.log("Success Lang!");
        console.log("Count:", res.quotes.length);
        if (res.quotes.length > 0) {
            console.log("First item:", res.quotes[0].symbol, res.quotes[0].shortName, res.quotes[0].region, res.quotes[0].currency);
        }
    } catch (e) {
        console.error("Failed Lang:", e.message);
    }

    try {
        console.log("Fetching india_day_gainers for region: IN");
        const res = await yf.screener({
            scrIds: 'india_day_gainers',
            count: 5,
            region: 'IN'
        }, { validateResult: false });

        console.log("Success Specific ID!");
        console.log("Count:", res.quotes.length);
        if (res.quotes.length > 0) {
            console.log("First item:", res.quotes[0].symbol, res.quotes[0].shortName, res.quotes[0].region, res.quotes[0].currency);
        }
    } catch (e) {
        console.error("Failed Specific ID:", e.message);
    }
}

testLang();

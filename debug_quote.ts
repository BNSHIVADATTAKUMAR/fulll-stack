import YahooFinance from 'yahoo-finance2';
const yahooFinance = new YahooFinance();

async function run() {
    const symbol = 'EICHERMOT.NS';
    // Match the modules used in lib/yahoo-finance.ts
    const queryOptions = {
        modules: [
            'summaryProfile',
            'summaryDetail',
            'assetProfile',
            'financialData',
            'defaultKeyStatistics',
            'price',
            'quoteType'
        ] as any
    };

    try {
        const result = await yahooFinance.quoteSummary(symbol, queryOptions);
        console.log("--- RESULT ---");
        console.log(JSON.stringify(result, null, 2));
    } catch (error) {
        console.error("Error:", error);
    }
}

run();

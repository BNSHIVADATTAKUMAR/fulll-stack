const YahooFinance = require('yahoo-finance2').default;
const yf = new YahooFinance();

async function test() {
    const symbols = ['^NSEI', '^BSESN', '^GSPC'];
    try {
        const quotes = await yf.quote(symbols);
        console.log(JSON.stringify(quotes, null, 2));
    } catch (e) {
        console.error(e);
    }
}
test();

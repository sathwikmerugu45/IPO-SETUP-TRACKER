# IPO Breakout Tracker - Complete Documentation

## 📋 Overview

The IPO Breakout Tracker is a comprehensive web-based system designed to help traders identify Indian IPO stocks that are approaching their listing day highs. This is particularly useful for catching "IPO setup" breakouts where stocks that initially declined from their listing day high are now approaching that resistance level.

---

## 🎯 Key Features

### 1. **Real-Time Stock Tracking**
- Monitors all IPO stocks from 2024, 2025, and 2026
- Shows current price vs. listing day high
- Calculates exact percentage distance from listing day high
- Filters out stocks that have already broken out above listing high

### 2. **Smart Filtering System**
- **Distance Filters:**
  - 0-2% Below (Hot Setup) - Imminent breakout candidates
  - 2-5% Below (Warm Setup) - Near-term opportunities
  - 5-10% Below - Medium-term watchlist
  - 10%+ Below - Long-term tracking
  - Above Listing High - Already broken out (excluded from setups)

- **Year Filters:** 2024, 2025, 2026
- **Search:** Real-time search by stock name or symbol
- **Sorting:** By distance, date, volume, or name

### 3. **Visual Indicators**
- **🔥 Hot Setup:** 0-2% below listing high (highest priority)
- **⚡ Warm Setup:** 2-5% below listing high
- **👀 Watching:** 5%+ below listing high
- **✅ Broken Out:** Already above listing high

### 4. **Auto-Refresh Capability**
- Configurable auto-refresh (default: 30 seconds)
- Manual refresh option
- Live API status indicator

### 5. **Data Export**
- Export filtered results to CSV
- Includes all key metrics
- Date-stamped filename

---

## 🏗️ System Architecture

### Frontend (HTML/JavaScript)
**Files:**
- `ipo-tracker.html` - Basic version with sample data
- `ipo-tracker-advanced.html` - Enhanced version with API integration

**Key Components:**
1. **Header Section**
   - Title and description
   - API connection status

2. **Control Panel**
   - Filter dropdowns
   - Search box
   - Action buttons
   - Auto-refresh toggle

3. **Statistics Dashboard**
   - Total stocks tracked
   - Hot setups count
   - Warm setups count
   - Broken out count
   - Average distance from high

4. **Data Table**
   - Sortable columns
   - Color-coded indicators
   - Action buttons for charting

### Backend (Python Flask)
**File:** `api_server.py`

**Endpoints:**

1. **GET /api/ipo-stocks**
   - Returns all IPO stocks with current data
   - Fetches real-time prices from NSE/Yahoo Finance
   - Calculates distance metrics
   - Response format:
   ```json
   {
     "success": true,
     "data": [
       {
         "symbol": "SHADOWFAX",
         "name": "Shadowfax Technologies",
         "listingDate": "2026-01-28",
         "issuePrice": 124,
         "listingHigh": 119.55,
         "currentPrice": 119.00,
         "volume": 2780000,
         "distance": -0.46,
         "hasBreachedHigh": false
       }
     ],
     "timestamp": "2026-02-11T10:30:00",
     "count": 8
   }
   ```

2. **GET /api/stock/{symbol}**
   - Get data for a single stock
   - Real-time price update

3. **POST /api/add-ipo**
   - Add new IPO to tracking list
   - Required fields: symbol, name, listingDate, issuePrice, listingDayHigh, nseSymbol

4. **GET /api/health**
   - Health check endpoint
   - Returns server status

5. **GET /api/stats**
   - Overall statistics
   - Aggregated metrics

---

## 🚀 Setup Instructions

### Option 1: Frontend Only (Demo Mode)

1. **Open the HTML file directly:**
   ```bash
   # Simply open ipo-tracker-advanced.html in a browser
   # Works with sample/mock data
   ```

2. **The system will work with pre-loaded sample data**
   - No backend required
   - Great for testing the interface
   - Update `CONFIG.USE_MOCK_DATA = true` in the JavaScript

### Option 2: Full System with Backend

1. **Install Python Dependencies:**
   ```bash
   pip install flask flask-cors requests
   ```

2. **Start the Backend Server:**
   ```bash
   python api_server.py
   ```
   - Server runs on `http://localhost:5000`
   - API available at `http://localhost:5000/api`

3. **Configure Frontend:**
   ```javascript
   // In ipo-tracker-advanced.html
   const CONFIG = {
       API_ENDPOINT: 'http://localhost:5000/api',
       REFRESH_INTERVAL: 30000,
       USE_MOCK_DATA: false  // Set to false for real API
   };
   ```

4. **Open Frontend:**
   ```bash
   # Open ipo-tracker-advanced.html in browser
   # Or use a local server:
   python -m http.server 8000
   # Then visit http://localhost:8000/ipo-tracker-advanced.html
   ```

---

## 🔌 API Integration Guide

### Available Data Sources

#### 1. NSE India API
```python
URL: https://www.nseindia.com/api/quote-equity?symbol=SYMBOL
Headers: {
    'User-Agent': 'Mozilla/5.0...',
    'Accept': 'application/json'
}
```

**Pros:**
- Official NSE data
- Most accurate
- Free

**Cons:**
- Requires proper headers
- Rate limiting
- May block automated requests

#### 2. Yahoo Finance API
```python
URL: https://query1.finance.yahoo.com/v8/finance/chart/SYMBOL.NS
```

**Pros:**
- Reliable
- Good coverage
- Free

**Cons:**
- Slight delay
- Requires `.NS` suffix for NSE stocks

#### 3. Alpha Vantage (Recommended for Production)
```python
URL: https://www.alphavantage.co/query
Params: {
    'function': 'GLOBAL_QUOTE',
    'symbol': 'SYMBOL.NSE',
    'apikey': 'YOUR_API_KEY'
}
```

**Pros:**
- Professional grade
- Stable
- Good documentation

**Cons:**
- Requires API key (free tier available)
- Rate limits

### Adding New IPO Stocks

**Method 1: Via API**
```bash
curl -X POST http://localhost:5000/api/add-ipo \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "NEWIPO",
    "name": "New IPO Company",
    "listingDate": "2026-02-15",
    "issuePrice": 100,
    "listingDayHigh": 105.50,
    "nseSymbol": "NEWIPO"
  }'
```

**Method 2: Direct in Code**
```python
# In api_server.py, add to IPO_DATABASE list:
{
    "symbol": "NEWIPO",
    "name": "New IPO Company",
    "listingDate": "2026-02-15",
    "issuePrice": 100,
    "listingDayHigh": 105.50,
    "nseSymbol": "NEWIPO"
}
```

---

## 📊 Understanding the Data

### Key Metrics Explained

1. **Listing Day High**
   - The highest price achieved on the first trading day
   - NOT the same as issue price
   - This is the resistance level to watch

2. **Current Price**
   - Real-time or delayed price
   - Updated per refresh interval

3. **Distance from High**
   - Formula: `((Current Price - Listing High) / Listing High) * 100`
   - Negative = Below listing high
   - Positive = Above listing high (broken out)

4. **Has Breached High**
   - Boolean flag indicating if stock ever crossed listing day high
   - Important: Stocks that have broken out are excluded from "setup" filters

### Setup Classification

```
🔥 HOT SETUP (0-2% below):
- Imminent breakout potential
- Highest priority for monitoring
- Example: Shadowfax at -0.46%

⚡ WARM SETUP (2-5% below):
- Near-term opportunity
- Good risk/reward
- Example: Swiggy at -4.40%

👀 WATCHING (5%+ below):
- Longer-term tracking
- May take time to set up
- Example: NTPC Green at -19.7%

✅ BROKEN OUT:
- Already above listing high
- Not a "setup" anymore
- Example: Hyundai at +10.8%
```

---

## 🎨 Customization Guide

### Changing Color Scheme

```css
/* In the <style> section */

/* Primary gradient */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
/* Change to your colors */

/* Hot setup indicator */
.setup-hot { background: #fecaca; color: #991b1b; }

/* Warm setup indicator */
.setup-warm { background: #fed7aa; color: #9a3412; }
```

### Adjusting Filters

```javascript
// In filterAndDisplay() function

// Change the percentage thresholds:
if (distanceFilter === '0-2' && distance > 2) distanceMatch = false;
// Modify 2 to your preferred threshold

// Add new filter options:
<option value="0-1">0-1% Below (Ultra Hot)</option>
```

### Adding New Columns

```html
<!-- In table header -->
<th onclick="sortByColumn('newColumn')">New Column</th>

<!-- In table body -->
<td>${stock.newValue}</td>
```

---

## ⚠️ Important Notes

### 1. Data Accuracy
- **Listing Day High:** Must be manually verified from NSE/BSE historical data
- **Current Price:** Depends on API used (may have 15-30 min delay)
- **Volume:** Intraday volume, resets daily

### 2. Rate Limiting
- NSE India: ~100 requests per hour
- Yahoo Finance: No strict limit but use responsibly
- Alpha Vantage: 5 API calls per minute (free tier)

### 3. Market Hours
- NSE trading hours: 9:15 AM - 3:30 PM IST
- Pre-market: 9:00 AM - 9:15 AM IST
- After-market: 3:40 PM - 4:00 PM IST

### 4. CORS Issues
- When running locally, you may encounter CORS errors
- Solution: Use the Flask backend with `flask-cors` installed
- Or use a local server instead of opening HTML directly

---

## 🐛 Troubleshooting

### Problem: "API Offline" status

**Solutions:**
1. Check if backend server is running (`python api_server.py`)
2. Verify `CONFIG.API_ENDPOINT` matches server URL
3. Check browser console for error messages
4. Try switching to mock data mode temporarily

### Problem: No data showing

**Solutions:**
1. Check browser console for JavaScript errors
2. Verify JSON format in API response
3. Check if filters are too restrictive
4. Try "All Stocks" filter option

### Problem: Incorrect stock prices

**Solutions:**
1. Verify API endpoints are working
2. Check if market is open (NSE hours)
3. Ensure proper headers are set
4. Try alternative data source (Yahoo Finance)

### Problem: Slow loading

**Solutions:**
1. Reduce number of API calls per refresh
2. Implement caching on backend
3. Increase refresh interval
4. Use CDN for static assets

---

## 📈 Advanced Features (Future Enhancements)

### 1. Historical Charts
```javascript
// Integrate TradingView widget
<div id="tradingview_chart"></div>
<script src="https://s3.tradingview.com/tv.js"></script>
```

### 2. Alert System
```javascript
// Browser notifications when hot setup appears
if (Notification.permission === "granted") {
    new Notification("🔥 New Hot Setup!", {
        body: `${stock.name} is ${distance}% from high`
    });
}
```

### 3. Database Integration
```python
# Replace list with SQLite/PostgreSQL
import sqlite3

def get_all_ipos():
    conn = sqlite3.connect('ipo_tracker.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ipos")
    return cursor.fetchall()
```

### 4. User Accounts
- Save custom watchlists
- Set personal alerts
- Track trading history

---

## 📝 Maintenance

### Daily Tasks
1. Verify all stock prices are updating
2. Check for new IPO listings
3. Review API usage limits

### Weekly Tasks
1. Add new IPOs to database
2. Remove very old IPOs (>2 years)
3. Update listing day highs if incorrect
4. Check for API endpoint changes

### Monthly Tasks
1. Review and optimize code
2. Update dependencies
3. Backup database
4. Analyze usage patterns

---

## 🔐 Security Considerations

1. **API Keys:** Store in environment variables, never commit to git
2. **Rate Limiting:** Implement on backend to prevent abuse
3. **Input Validation:** Sanitize all user inputs
4. **HTTPS:** Use HTTPS in production
5. **Authentication:** Add if making public

---

## 📞 Support & Resources

### Official APIs
- NSE India: https://www.nseindia.com
- Yahoo Finance: https://finance.yahoo.com
- Alpha Vantage: https://www.alphavantage.co

### Trading Platforms
- TradingView: https://www.tradingview.com
- MoneyControl: https://www.moneycontrol.com
- Screener.in: https://www.screener.in

### IPO Data
- Chittorgarh: https://www.chittorgarh.com
- IPO Central: https://ipocentral.in

---

## 📄 License

This is a personal trading tool. Use at your own risk.  
Not financial advice. Always do your own research.

---

**Version:** 1.0  
**Last Updated:** February 11, 2026  
**Created By:** IPO Breakout Tracker Team

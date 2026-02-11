# 🚀 IPO Breakout Tracker

## Real-Time Indian IPO Stock Monitoring System

Track IPO stocks approaching their listing day highs to catch breakout opportunities before they happen.

---

## ✨ Features

- 📊 **Real-time stock price tracking** from NSE/BSE APIs
- 🎯 **Smart filtering** - Find stocks 0-2% below listing day high
- 🔄 **Auto-refresh** - Configurable refresh intervals
- 📈 **Visual indicators** - Hot/Warm/Watching setup classifications
- 💾 **Export to CSV** - Save your watchlist
- 🔍 **Advanced search** - Filter by name, symbol, year, or distance
- 📱 **Responsive design** - Works on desktop, tablet, and mobile

---

## 🚀 Quick Start

### Option 1: Demo Mode (No Installation Required)

1. Download `ipo-tracker-advanced.html`
2. Open in any modern web browser
3. Uses sample data for demonstration

### Option 2: Full System with Live Data

1. **Install Python dependencies:**
   ```bash
   pip install flask flask-cors requests
   ```

2. **Start the backend server:**
   ```bash
   python api_server.py
   ```

3. **Configure frontend:**
   - Open `ipo-tracker-advanced.html`
   - Set `USE_MOCK_DATA: false` in the JavaScript code
   - Update `API_ENDPOINT` if needed

4. **Access the application:**
   - Open `ipo-tracker-advanced.html` in browser
   - Or serve via HTTP: `python -m http.server 8000`

---

## 📋 What is an "IPO Setup"?

An IPO setup occurs when:
1. A stock lists on the exchange and makes a high on Day 1
2. The stock price declines from that initial high
3. The stock approaches that listing day high again (within 0-2%)
4. The stock has NEVER breached that high since listing

**Why it matters:** The listing day high acts as a resistance level. When a stock approaches it again, it often triggers a breakout with strong momentum.

**Example:** Shadowfax Technologies
- Listed: Jan 28, 2026
- Listing Day High: ₹119.55
- Current Price: ₹119.00
- Distance: -0.46% (HOT SETUP 🔥)

---

## 🎯 Filter Guide

| Filter | Distance | Priority | Usage |
|--------|----------|----------|-------|
| 🔥 Hot Setup | 0-2% below | Highest | Imminent breakout candidates |
| ⚡ Warm Setup | 2-5% below | High | Near-term opportunities |
| 👀 Watching | 5-10% below | Medium | Medium-term tracking |
| 📊 Long-term | 10%+ below | Low | Long-term watchlist |

---

## 📊 Current Tracked Stocks (Sample)

| Stock | Symbol | Listing Date | Listing High | Current | Distance | Status |
|-------|--------|--------------|--------------|---------|----------|--------|
| Shadowfax Technologies | SHADOWFAX | Jan 28, 2026 | ₹119.55 | ₹119.00 | -0.46% | 🔥 Hot |
| Swiggy Ltd | SWIGGY | Nov 13, 2024 | ₹420.00 | ₹401.50 | -4.40% | ⚡ Warm |
| Hyundai Motor India | HYUNDAI | Oct 22, 2024 | ₹1968.80 | ₹2180.80 | +10.8% | ✅ Broken Out |
| NTPC Green Energy | NTPCGREEN | Nov 27, 2024 | ₹111.50 | ₹89.47 | -19.7% | 👀 Watching |

---

## 🔧 Configuration

### Backend API Settings

Edit `api_server.py`:

```python
# Configuration
NSE_BASE_URL = "https://www.nseindia.com/api"
REFRESH_INTERVAL = 30  # seconds
```

### Frontend Settings

Edit `ipo-tracker-advanced.html`:

```javascript
const CONFIG = {
    API_ENDPOINT: 'http://localhost:5000/api',
    REFRESH_INTERVAL: 30000,  // 30 seconds
    USE_MOCK_DATA: false  // true for demo mode
};
```

---

## 📁 File Structure

```
ipo-breakout-tracker/
├── ipo-tracker-advanced.html    # Main frontend (recommended)
├── ipo-tracker.html             # Basic version
├── api_server.py                # Backend API server
├── README.md                    # This file
├── DOCUMENTATION.md             # Full documentation
└── requirements.txt             # Python dependencies
```

---

## 🔌 API Endpoints

### GET /api/ipo-stocks
Get all IPO stocks with current data

**Response:**
```json
{
  "success": true,
  "data": [...],
  "timestamp": "2026-02-11T10:30:00",
  "count": 8
}
```

### GET /api/stock/{symbol}
Get single stock data

### POST /api/add-ipo
Add new IPO to tracking list

### GET /api/health
Health check endpoint

---

## 🎨 Screenshots

### Main Dashboard
- Live stock table with color-coded indicators
- Real-time statistics dashboard
- Advanced filtering and search

### Features
- Auto-refresh toggle
- Export to CSV
- Click-through to TradingView charts
- Responsive design for all devices

---

## 🛠️ Technical Stack

**Frontend:**
- Pure HTML/CSS/JavaScript
- No framework dependencies
- Responsive design with CSS Grid/Flexbox

**Backend:**
- Python 3.8+
- Flask web framework
- Requests library for API calls

**Data Sources:**
- NSE India API (Primary)
- Yahoo Finance API (Fallback)
- Alpha Vantage (Optional, for production)

---

## 📈 Usage Tips

1. **Start with Hot Setups filter** (0-2% below)
   - These are the most immediate opportunities
   - Monitor closely during market hours

2. **Set auto-refresh to 30 seconds**
   - Balance between real-time data and API limits
   - Increase to 60s for more stable connections

3. **Use the search function**
   - Quickly find specific stocks
   - Filter by company name or symbol

4. **Export to CSV for analysis**
   - Save daily snapshots
   - Track setup evolution over time

5. **Click chart button for detailed analysis**
   - Opens TradingView for technical analysis
   - Check volume, patterns, support/resistance

---

## ⚠️ Important Disclaimers

1. **Not Financial Advice**
   - This is a tracking tool only
   - Always do your own research
   - Consult a financial advisor

2. **Data Accuracy**
   - Prices may be delayed 15-30 minutes
   - Listing day highs should be verified
   - API availability varies

3. **Trading Risks**
   - Stock trading involves risk of loss
   - Past performance doesn't guarantee future results
   - Only trade with money you can afford to lose

---

## 🐛 Known Issues

1. **NSE API Rate Limiting**
   - Solution: Use Yahoo Finance as fallback
   - Consider paid API for production use

2. **CORS Errors**
   - Solution: Run backend server
   - Or use local HTTP server

3. **Market Hours**
   - Prices only update during NSE hours (9:15 AM - 3:30 PM IST)
   - After-hours data may be stale

---

## 🚦 Roadmap

- [ ] Add price alerts/notifications
- [ ] Integrate live charts
- [ ] Add historical performance tracking
- [ ] Implement user accounts and watchlists
- [ ] Mobile app version
- [ ] Add more technical indicators
- [ ] Support for SME IPOs
- [ ] Add news integration

---

## 🤝 Contributing

This is a personal trading tool, but suggestions are welcome!

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Submit a pull request

---

## 📞 Support

For issues or questions:
- Check DOCUMENTATION.md for detailed guide
- Review troubleshooting section
- Verify API endpoints are working

---

## 📄 License

Free to use for personal trading. Not for commercial redistribution.

---

## 🙏 Acknowledgments

- NSE India for market data
- TradingView for charting integration
- All IPO investors and traders

---

**Happy Trading! 🚀📈**

*Remember: The best setup is the one you understand and can execute confidently.*

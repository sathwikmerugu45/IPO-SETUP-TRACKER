"""
IPO Breakout Tracker - Backend API Server
This server fetches real-time stock data from various APIs and serves it to the frontend
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
from datetime import datetime, timedelta
import json
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Configuration
NSE_BASE_URL = "https://www.nseindia.com/api"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json',
    'Accept-Language': 'en-US,en;q=0.9',
}

# IPO Database - This should be updated regularly
# In production, this would come from a database
IPO_DATABASE = [
    {
        "symbol": "SHADOWFAX",
        "name": "Shadowfax Technologies",
        "listingDate": "2026-01-28",
        "issuePrice": 124,
        "listingDayHigh": 119.55,
        "nseSymbol": "SHADOWFAX"
    },
    {
        "symbol": "SWIGGY",
        "name": "Swiggy Ltd",
        "listingDate": "2024-11-13",
        "issuePrice": 390,
        "listingDayHigh": 420,
        "nseSymbol": "SWIGGY"
    },
    {
        "symbol": "HYUNDAI",
        "name": "Hyundai Motor India",
        "listingDate": "2024-10-22",
        "issuePrice": 1960,
        "listingDayHigh": 1968.80,
        "nseSymbol": "HYUNDAIMOT"
    },
    {
        "symbol": "NTPCGREEN",
        "name": "NTPC Green Energy",
        "listingDate": "2024-11-27",
        "issuePrice": 108,
        "listingDayHigh": 111.50,
        "nseSymbol": "NTPCGREEN"
    },
    {
        "symbol": "VISHAL",
        "name": "Vishal Mega Mart",
        "listingDate": "2024-12-18",
        "issuePrice": 78,
        "listingDayHigh": 104,
        "nseSymbol": "VISHAL"
    },
    {
        "symbol": "BCCL",
        "name": "Bharat Coking Coal",
        "listingDate": "2026-01-19",
        "issuePrice": 23,
        "listingDayHigh": 45.21,
        "nseSymbol": "BCCL"
    },
    {
        "symbol": "BAJAJHFL",
        "name": "Bajaj Housing Finance",
        "listingDate": "2024-09-11",
        "issuePrice": 70,
        "listingDayHigh": 150,
        "nseSymbol": "BAJAJHFL"
    },
    {
        "symbol": "OLA",
        "name": "Ola Electric Mobility",
        "listingDate": "2024-08-09",
        "issuePrice": 76,
        "listingDayHigh": 91.20,
        "nseSymbol": "OLAELEC"
    }
]


class StockDataFetcher:
    """Handles fetching stock data from multiple sources"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def fetch_nse_quote(self, symbol):
        """Fetch current price from NSE India"""
        try:
            url = f"{NSE_BASE_URL}/quote-equity?symbol={symbol}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'currentPrice': data['priceInfo']['lastPrice'],
                    'volume': data['preOpenMarket']['totalTradedVolume'],
                    'high': data['priceInfo']['intraDayHighLow']['max'],
                    'low': data['priceInfo']['intraDayHighLow']['min'],
                    'change': data['priceInfo']['change'],
                    'pChange': data['priceInfo']['pChange']
                }
        except Exception as e:
            print(f"Error fetching NSE data for {symbol}: {e}")
        
        return None
    
    def fetch_yahoo_finance(self, symbol):
        """Fetch data from Yahoo Finance API (Alternative)"""
        try:
            # Yahoo Finance API endpoint
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}.NS"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                quote = data['chart']['result'][0]['meta']
                return {
                    'currentPrice': quote['regularMarketPrice'],
                    'volume': quote['regularMarketVolume'],
                    'high': quote['regularMarketDayHigh'],
                    'low': quote['regularMarketDayLow']
                }
        except Exception as e:
            print(f"Error fetching Yahoo Finance data for {symbol}: {e}")
        
        return None
    
    def get_historical_high(self, symbol, date):
        """Check if stock has breached listing day high"""
        try:
            # This would query historical data to check if the listing day high was ever breached
            # For now, we'll implement a simple check
            url = f"{NSE_BASE_URL}/historical/cm/equity?symbol={symbol}&from={date}&to={datetime.now().strftime('%d-%m-%Y')}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                # Check if any day's high exceeded the listing day high
                # Implementation would go here
                pass
        except Exception as e:
            print(f"Error fetching historical data: {e}")
        
        return False


fetcher = StockDataFetcher()


@app.route('/api/ipo-stocks', methods=['GET'])
def get_ipo_stocks():
    """Main endpoint to get all IPO stocks with current data"""
    try:
        results = []
        
        for ipo in IPO_DATABASE:
            # Fetch current price
            stock_data = fetcher.fetch_nse_quote(ipo['nseSymbol'])
            
            # If NSE fails, try Yahoo Finance
            if not stock_data:
                stock_data = fetcher.fetch_yahoo_finance(ipo['symbol'])
            
            # Use fallback data if APIs fail (for demo purposes)
            if not stock_data:
                stock_data = {
                    'currentPrice': ipo.get('fallbackPrice', ipo['issuePrice']),
                    'volume': 1000000,
                    'high': ipo['listingDayHigh'],
                    'low': ipo['issuePrice']
                }
            
            # Calculate metrics
            current_price = stock_data['currentPrice']
            listing_high = ipo['listingDayHigh']
            distance = ((current_price - listing_high) / listing_high) * 100
            
            # Check if stock has breached the listing day high
            has_breached = current_price > listing_high
            
            result = {
                'symbol': ipo['symbol'],
                'name': ipo['name'],
                'listingDate': ipo['listingDate'],
                'issuePrice': ipo['issuePrice'],
                'listingHigh': listing_high,
                'currentPrice': current_price,
                'volume': stock_data['volume'],
                'distance': round(distance, 2),
                'hasBreachedHigh': has_breached,
                'high': stock_data.get('high', listing_high),
                'low': stock_data.get('low', ipo['issuePrice'])
            }
            
            results.append(result)
            
            # Small delay to avoid rate limiting
            time.sleep(0.1)
        
        return jsonify({
            'success': True,
            'data': results,
            'timestamp': datetime.now().isoformat(),
            'count': len(results)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/stock/<symbol>', methods=['GET'])
def get_single_stock(symbol):
    """Get data for a single stock"""
    try:
        # Find IPO in database
        ipo = next((x for x in IPO_DATABASE if x['symbol'] == symbol), None)
        
        if not ipo:
            return jsonify({'success': False, 'error': 'Stock not found'}), 404
        
        # Fetch current data
        stock_data = fetcher.fetch_nse_quote(ipo['nseSymbol']) or fetcher.fetch_yahoo_finance(ipo['symbol'])
        
        if not stock_data:
            return jsonify({'success': False, 'error': 'Unable to fetch stock data'}), 500
        
        current_price = stock_data['currentPrice']
        listing_high = ipo['listingDayHigh']
        distance = ((current_price - listing_high) / listing_high) * 100
        
        result = {
            'symbol': ipo['symbol'],
            'name': ipo['name'],
            'listingDate': ipo['listingDate'],
            'issuePrice': ipo['issuePrice'],
            'listingHigh': listing_high,
            'currentPrice': current_price,
            'volume': stock_data['volume'],
            'distance': round(distance, 2),
            'hasBreachedHigh': current_price > listing_high
        }
        
        return jsonify({'success': True, 'data': result})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/add-ipo', methods=['POST'])
def add_ipo():
    """Add a new IPO to the tracking list"""
    try:
        data = request.json
        
        required_fields = ['symbol', 'name', 'listingDate', 'issuePrice', 'listingDayHigh', 'nseSymbol']
        for field in required_fields:
            if field not in data:
                return jsonify({'success': False, 'error': f'Missing field: {field}'}), 400
        
        # Add to database (in production, save to actual database)
        IPO_DATABASE.append(data)
        
        return jsonify({'success': True, 'message': 'IPO added successfully'})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'tracked_stocks': len(IPO_DATABASE)
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get overall statistics"""
    try:
        hot_setups = 0
        warm_setups = 0
        broken_out = 0
        
        # This would fetch real-time data for all stocks
        # For now, using sample data
        
        return jsonify({
            'success': True,
            'stats': {
                'totalStocks': len(IPO_DATABASE),
                'hotSetups': hot_setups,
                'warmSetups': warm_setups,
                'brokenOut': broken_out
            }
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    print("Starting IPO Breakout Tracker API Server...")
    print("Server running on http://localhost:5000")
    print(f"Tracking {len(IPO_DATABASE)} IPO stocks")
    app.run(debug=True, host='0.0.0.0', port=5000)

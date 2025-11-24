import argparse  # For command-line argument parsing
from api_client import APIClient  # Import our APIClient class

def main():
    """
    Main CLI entry point.
    
    Line-by-line:
    - Create argument parser
    - Add arguments for service type, location, days, etc.
    - Parse arguments
    - Create APIClient instance
    - Call appropriate method based on service
    """
    parser = argparse.ArgumentParser(
        description="API Client CLI - Fetch Weather and Stock Data",
        epilog="""
Examples:
  python apiclient.py --service weather --location "Riyadh" --days 7
  python apiclient.py --service weather --location "Dubai" --days 3
        """
    )
    
    # Add command-line arguments
    parser.add_argument('--service', required=True, 
                        choices=['weather', 'stock'],
                        help="Service to use (weather or stock)")
    parser.add_argument('--location', help="Location for weather (e.g., Riyadh)")
    parser.add_argument('--days', type=int, default=7, 
                        help="Number of days for weather forecast (default: 7)")
    parser.add_argument('--symbol', help="Stock symbol (e.g., AAPL)")
    parser.add_argument('--period', help="Period for stock data (e.g., 30d)")
    parser.add_argument('--json', action='store_true', 
                        help="Display raw JSON output")
    
    args = parser.parse_args()
    
    # Create API client instance
    client = APIClient()
    
    # Handle weather service
    if args.service == 'weather':
        if not args.location:
            print("❌ --location is required for weather service")
            return
        
        # Fetch weather data
        data = client.get_weather(args.location, args.days)
        
        if data:
            if args.json:
                # Show raw JSON
                client.display_json(data)
            else:
                # Show formatted weather
                client.display_weather(data)
    
    # Handle stock service (placeholder for now)
    elif args.service == 'stock':
        print("📈 Stock service coming soon!")
        print(f"   Would fetch data for {args.symbol} over {args.period}")

if __name__ == '__main__':
    main()

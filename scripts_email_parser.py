# scripts/email_parser.py
import re
from bs4 import BeautifulSoup

def parse_aog_email(email_html_body):
    """
    Parses incoming HTML emails from Republic Airways AOG requests.
    Extracts all 9 data elements from the structured table format.
    """
    soup = BeautifulSoup(email_html_body, 'html.parser')
    
    table = soup.find('table')
    if not table:
        return None
        
    rows = table.find_all('tr')
    if len(rows) < 2:
        return None
        
    # The second row contains the actual data values
    data_row = rows[1]
    data_cells = [cell.get_text(strip=True) for cell in data_row.find_all(['td', 'th'])]
    
    if len(data_cells) < 9:
        return None
        
    # Map raw fields to structured key-value pairs
    aog_request = {
        "mr_number": data_cells[0],
        "priority": data_cells[1],
        "tail_number": data_cells[2],
        "req_part_num": data_cells[3],
        "part_num": data_cells[4],
        "description": data_cells[5],
        "category": data_cells[6],
        "quantity": data_cells[7],
        "station_ref": data_cells[8]  # e.g., 'SDF-HNGR' or 'IND-HNGR'
    }
    return aog_request

if __name__ == '__main__':
    # Sample HTML mock for validation
    mock_html = '''
    <table>
        <tr><th>MR #</th><th>Priority</th><th>A/C #</th><th>Req Part #</th><th>Part #</th><th>Part Description</th><th>Part Category</th><th>Qty</th><th>Ref #</th></tr>
        <tr><td>MR-147856-2026</td><td>AOG</td><td>763YX</td><td>06655300-501</td><td>06655300-501</td><td>BS ANTENNA (UA STARLINK WIFI)</td><td>REPAIRABLE</td><td>1</td><td>SDF-HNGR</td></tr>
    </table>
    '''
    parsed_data = parse_aog_email(mock_html)
    print("Parsed Result:", parsed_data)

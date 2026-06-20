import json
import os

def load_data():
    data_file = "corporate_registry.json"
    if not os.path.exists(data_file):
        print(f"[-] Error: {data_file} not found.")
        return None
    with open(data_file, "r") as f:
        return json.load(f)

def search_company(query, data):
    query = query.lower()
    results = []
    for company in data["companies"]:
        if query in company["company_name"].lower() or query in company["company_number"]:
            results.append(company)
    return results

if __name__ == "__main__":
    print("====================================")
    print("      CORPORATE REGISTRY CLIENT      ")
    print("====================================")
    
    data = load_data()
    if data:
        q = input("[?] Enter Company Name or Number: ").strip()
        matches = search_company(q, data)
        
        if matches:
            for c in matches:
                print(f"\n[+] Company: {c['company_name']}")
                print(f"    Number: {c['company_number']}")
                print(f"    Incorporated: {c['incorporation_date']}")
                print(f"    Status: {c['status']}")
                print(f"    Registered Office: {c['office_address']}")
                print("    Officers:")
                for officer in c['officers']:
                    print(f"      - {officer['name']} ({officer['role']})")
                    print(f"        Nationality: {officer['nationality']}")
                    print(f"        Appointed: {officer['appointed_on']}")
                    print(f"        Birth Date: {officer['birth_month_year']}")
        else:
            print("\n[-] No matching records found in database registry.")
    input("\nPress Enter to exit...")

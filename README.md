
## Usage

### Basic Usage

Check a single domain name with default TLDs (.com, .ai, .io, .co, .app, .dev):
domain-checker -n myapp

Check multiple domain names:
domain-checker -n myapp yourapp theirapp

Specify custom TLD extensions:
domain-checker -n myapp -t com net org io ai

### Advanced Options

#### Quiet Mode

Suppress progress messages for cleaner output:

domain-checker -n myapp -q

#### Available Domains Only

Display only domains that are available for registration:

domain-checker -n myapp yourapp -t com io ai --available-only


#### Taken Domains Only

Display only domains that are already registered:

domain-checker -n myapp yourapp -t com io ai --taken-only


### Input from File

Create a text file with domain names (one per line):
cat > names.txt << EOF
myapp
yourapp
testapp
brandname
EOF


Run the checker using the file:

domain-checker -f names.txt -t com ai io

### Output Control

Save results to a file:
domain-checker -n myapp -o results.txt
text

Combine with filtering:

domain-checker -n myapp yourapp -t com io --available-only -o available_domains.txt

text

## Python Library Usage

Domain Checker can also be used as a Python library in your own projects:

### Basic Example

from domain_checker import is_domain_registered

Check a single domain
is_registered, reason = is_domain_registered('google.com')
print(f"Status: {'Taken' if is_registered else 'Available'}")
print(f"Reason: {reason}")

text

### Checking Multiple Domains

from domain_checker import check_domains

Define names and TLDs to check
names = ['myapp', 'yourapp', 'testapp']
tlds = ['com', 'ai', 'io', 'co']

Perform the check
available, taken = check_domains(names, tlds, verbose=False)

Process results
print(f"Found {len(available)} available domains:")
for domain, reason in available:
print(f" - {domain}: {reason}")

print(f"\nFound {len(taken)} registered domains:")
for domain, reason in taken:
print(f" - {domain}: {reason}")

text

### Custom Integration

from domain_checker import check_dns_records, normalize_name

Normalize a brand name
normalized = normalize_name("My Brand Name!")
print(f"Normalized: {normalized}") # Output: mybrandname

Check DNS records for a domain
records = check_dns_records("example.com")
print(f"DNS records found: {records}") # Output: ['A', 'NS', 'MX']

text

## Technical Details

### How It Works

Domain Checker uses a sophisticated two-phase verification process:

#### Phase 1: DNS Record Lookup
The tool queries DNS servers for the following record types:
- **A records**: IPv4 address mappings
- **AAAA records**: IPv6 address mappings
- **NS records**: Nameserver information
- **MX records**: Mail exchange servers

If any of these records exist, the domain is confirmed as registered. This method is fast and reliable for actively used domains.

#### Phase 2: WHOIS Database Query
For domains without DNS records, the tool performs a WHOIS lookup to check:
- Domain registration status
- Creation date
- Registrar information
- Domain status codes

This secondary check catches recently registered domains that haven't configured DNS yet, as well as parked domains.

### Accuracy

The dual-verification approach provides:
- **High accuracy**: Minimizes false positives compared to WHOIS-only checkers
- **Real-time data**: Queries live DNS servers and WHOIS databases
- **Comprehensive coverage**: Catches both active and newly registered domains

### Performance

- DNS queries are performed concurrently where possible
- Average check time: 0.5-2 seconds per domain
- Bulk checking is optimized for efficiency

## Requirements

### Runtime Dependencies
- Python >= 3.7
- dnspython >= 2.0.0
- python-whois >= 0.7.3

### Development Dependencies
- pytest (for running tests)
- setuptools (for package building)

## Development

### Setting Up Development Environment

Clone the repository
git clone https://github.com/Shayan-Zavvarei/Domain-Checker.git
cd Domain-Checker

Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

Install dependencies
pip install -r requirements.txt

Install in development mode
pip install -e .

text

### Running Tests

python -m pytest tests/ -v

text

### Project Structure

Domain-Checker/
├── domain_checker/ # Main package directory
│ ├── init.py # Package initialization
│ ├── checker.py # Core domain checking logic
│ └── cli.py # Command-line interface
├── tests/ # Test suite
│ └── test_checker.py # Unit tests
├── README.md # This file
├── LICENSE # License information
├── pyproject.toml # Package configuration
├── requirements.txt # Dependencies
└── .gitignore # Git ignore rules

text

## Command Reference

usage: domain-checker [-h] (-n NAMES [NAMES ...] | -f FILE)
[-t TLDS [TLDS ...]] [-o OUTPUT]
[--available-only] [--taken-only] [-q]

Check domain availability for multiple name and TLD combinations.

required arguments (one of):
-n, --names NAMES [NAMES ...]
Domain names to check (space-separated)
-f, --file FILE File containing domain names (one per line)

optional arguments:
-h, --help Show this help message and exit
-t, --tlds TLDS [TLDS ...]
TLD extensions to check
(default: com ai io co app dev)
-o, --output OUTPUT Save results to specified file
--available-only Show only available domains
--taken-only Show only taken/registered domains
-q, --quiet Suppress progress messages

text

## Examples

### Example 1: Quick Brand Check

Check if "mybrand" is available across common TLDs:

domain-checker -n mybrand

text

### Example 2: Startup Name Research

Check multiple potential names for your startup:

domain-checker -n techflow datawave cloudify aicore -t com io ai --available-only

text

### Example 3: Batch Processing

Process a large list of domains from a file:

domain-checker -f candidates.txt -t com net org -o results.txt -q

text

### Example 4: Custom TLD Set

Focus on modern and tech-focused TLDs:

domain-checker -n myproject -t ai io dev tech app

text

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'domain_checker'`
- **Solution**: Ensure the package is installed with `pip install pydomain-checker`

**Issue**: Slow checking speed
- **Solution**: Some WHOIS servers have rate limits. Use fewer domains per batch or add delays.

**Issue**: DNS resolution errors
- **Solution**: Check your internet connection and DNS settings. Try using a different DNS server.

**Issue**: All domains show as available (false positives)
- **Solution**: Verify your internet connection. Some corporate firewalls block WHOIS queries.

### Getting Help

If you encounter issues:
1. Check the [GitHub Issues](https://github.com/Shayan-Zavvarei/Domain-Checker/issues) page
2. Search for similar problems in closed issues
3. Open a new issue with detailed information about your problem

## Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Use the GitHub Issues page
2. Include Python version and OS information
3. Provide steps to reproduce the issue
4. Include relevant error messages

### Suggesting Features

1. Open an issue with the "enhancement" label
2. Clearly describe the proposed feature
3. Explain the use case and benefits

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes with clear commit messages
4. Add tests for new functionality
5. Ensure all tests pass: `pytest tests/`
6. Update documentation as needed
7. Submit a pull request with a clear description

### Code Style

- Follow PEP 8 guidelines
- Use descriptive variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and modular

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**Shayan Zavvarei**

- GitHub: [@Shayan-Zavvarei](https://github.com/Shayan-Zavvarei)
- PyPI: [pydomain-checker](https://pypi.org/project/pydomain-checker/)
- Project Link: [https://github.com/Shayan-Zavvarei/Domain-Checker](https://github.com/Shayan-Zavvarei/Domain-Checker)

## Acknowledgments

- Built with [dnspython](https://www.dnspython.org/) for DNS queries
- WHOIS lookups powered by [python-whois](https://github.com/richardpenman/whois)
- Inspired by the need for accurate domain availability checking

---

**Note**: This tool queries public DNS and WHOIS servers. Always verify availability directly with domain registrars before making purchase decisions.

Made with Python by Shayan Zavvarei

## Usage 
### Basic Usage 
Check a single domain name with default TLDs ( `.com`, `.ai`, `.io`, `.co`, `.app`, `.dev`):
```bash
domain-checker -n myapp
```
#### Check multiple domain names:
```bash
domain-checker -n myapp yourapp theirapp
```
#### Specify custom TLD extensions:
```bash
domain-checker -n myapp -t com net org io ai
```
## Advanced Options
### Quiet Mode
#### Suppress progress messages for cleaner output:
```bash
domain-checker -n myapp yourapp -t com io ai --available-only
```
#### Available Domains Only
Display only domains that are available for registration:
```bash
domain-checker -n myapp yourapp -t com io ai --available-only
```
#### Taken Domains Only
Display only domains that are already registered:
```bash  
domain-checker -n myapp yourapp -t com io ai --taken-only
```
#### Input from File
Create a text file with domain names (one per line):
```bash
cat > names.txt << EOF
myapp
yourapp
testapp
brandname
EOF
``` 

Run the checker using the file:
```bash
domain-checker -f names.txt -t com ai io
```
#### Output Control
Save results to a file:
```bash 
domain-checker -n myapp -o results.txt
```
Combine with filtering:
```bash
domain-checker -n myapp yourapp -t com io --available-only -o available_domains.txt
```
## Python Library Usage
Domain Checker can also be used as a Python library in your own projects.
### Basic Example
```python
from domain_checker import is_domain_registered

# Check a single domain
is_registered, reason = is_domain_registered('google.com')
print(f"Status: {'Taken' if is_registered else 'Available'}")
print(f"Reason: {reason}")
```
#### Checking Multiple Domains
```python
from domain_checker import check_domains

# Define names and TLDs to check
names = ['myapp', 'yourapp', 'testapp']
tlds = ['com', 'ai', 'io', 'co']

# Perform the check
available, taken = check_domains(names, tlds, verbose=False)

# Process results
print(f"Found {len(available)} available domains:")
for domain, reason in available:
    print(f" - {domain}: {reason}")

print(f"\nFound {len(taken)} registered domains:")
for domain, reason in taken:
    print(f" - {domain}: {reason}")
```
#### Custom Integration
```python
from domain_checker import check_dns_records, normalize_name

# Normalize a brand name
normalized = normalize_name("My Brand Name!")
print(f"Normalized: {normalized}")  # Output: mybrandname

# Check DNS records for a domain
records = check_dns_records("example.com")
print(f"DNS records found: {records}")  # Output: ['A', 'NS', 'MX']
```
## Technical Details
### How It Works
Domain Checker uses a sophisticated two-phase verification process:

### Phase 1: DNS Record Lookup
The tool queries DNS servers for the following record types:

* A records: IPv4 address mappings
* AAAA records: IPv6 address mappings
* NS records: Nameserver information
* MX records: Mail exchange servers
If any of these records exist, the domain is confirmed as registered. This method is fast and reliable for actively used domains.

### Phase 2: WHOIS Database Query
For domains without DNS records, the tool performs a WHOIS lookup to check:

* Domain registration status
* Creation date
* Registrar information
* Domain status codes
This secondary check catches recently registered domains that haven't configured DNS yet, as well as parked domains.

### Accuracy
The dual-verification approach provides:

* **High accuracy**: Minimizes false positives compared to WHOIS-only checkers
* **Real-time data**: Queries live DNS servers and WHOIS databases
* **Comprehensive coverage**: Catches both active and newly registered domains
### Performance
* DNS queries are performed concurrently where possible
* Average check time: 0.5–2 seconds per domain
* Bulk checking is optimized for efficiency
## Requirements
### Runtime Dependencies
Python >= 3.7
`dnspython` >= 2.0.0
`python-whois` >= 0.7.3
### Development Dependencies
`pytest` (for running tests)
`setuptools` (for package building)
## Development
### Setting up development Environment
```bash
# Clone the repository
git clone https://github.com/Shayan-Zavvarei/Domain-Checker.git
cd Domain-Checker

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```
### Running Test 
```bash
python -m pytest tests/ -v
```
## Project Structure 
```bash
Domain-Checker/
├── domain_checker/            # Main package directory
│   ├── __init__.py            # Package initialization
│   ├── checker.py             # Core domain checking logic
│   └── cli.py                 # Command-line interface
├── tests/                     # Test suite
│   └── test_checker.py        # Unit tests
├── README.md                  # This file
├── LICENSE                    # License information
├── pyproject.toml             # Package configuration
├── requirements.txt           # Dependencies
└── .gitignore                 # Git ignore rules
```
## Command Reference 
```text 
usage: domain-checker [-h] (-n NAMES [NAMES ...] | -f FILE)
                      [-t TLDS [TLDS ...]] [-o OUTPUT]
                      [--available-only] [--taken-only] [-q]

Check domain availability for multiple name and TLD combinations.

required arguments (one of):
  -n, --names NAMES [NAMES ...]
                        Domain names to check (space-separated)
  -f, --file FILE       File containing domain names (one per line)

optional arguments:
  -h, --help            Show this help message and exit
  -t, --tlds TLDS [TLDS ...]
                        TLD extensions to check
                        (default: com ai io co app dev)
  -o, --output OUTPUT   Save results to specified file
  --available-only      Show only available domains
  --taken-only          Show only taken/registered domains
  -q, --quiet           Suppress progress messages
```

## Examples

### Example 1: Quick Brand Check

Check if "mybrand" is available across common TLDs:
```bash
domain-checker -n mybrand
```

### Example 2: Startup Name Research

Check multiple potential names for your startup:
```bash
domain-checker -n techflow datawave cloudify aicore -t com io ai --available-only
```

### Example 3: Batch Processing

Process a large list of domains from a file:
```bash 
domain-checker -f candidates.txt -t com net org -o results.txt -q
```

### Example 4: Custom TLD Set

Focus on modern and tech-focused TLDs:
```bash
domain-checker -n myproject -t ai io dev tech app
```

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'domain_checker'`
- **Solution**: Ensure the package is installed with `pip install pydomain-checker`

**Issue**: Slow checking speed
- **Solution**: Some WHOIS servers have rate limits. Use fewer domains per batch or add delays.

**Issue**: DNS resolution errors
- **Solution**: Check your internet connection and DNS settings. Try using a different DNS server.

**Issue**: All domains show as available (false positives)
- **Solution**: Verify your internet connection. Some corporate firewalls block WHOIS queries.

### Getting Help

If you encounter issues:
1. Check the [GitHub Issues](https://github.com/Shayan-Zavvarei/Domain-Checker/issues) page
2. Search for similar problems in closed issues
3. Open a new issue with detailed information about your problem

## Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Use the GitHub Issues page
2. Include Python version and OS information
3. Provide steps to reproduce the issue
4. Include relevant error messages

### Suggesting Features

1. Open an issue with the "enhancement" label
2. Clearly describe the proposed feature
3. Explain the use case and benefits

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes with clear commit messages
4. Add tests for new functionality
5. Ensure all tests pass: `pytest tests/`
6. Update documentation as needed
7. Submit a pull request with a clear description

### Code Style

- Follow PEP 8 guidelines
- Use descriptive variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and modular

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**Shayan Zavvarei**

- GitHub: [@Shayan-Zavvarei](https://github.com/Shayan-Zavvarei)
- PyPI: [pydomain-checker](https://pypi.org/project/pydomain-checker/)
- Project Link: [https://github.com/Shayan-Zavvarei/Domain-Checker](https://github.com/Shayan-Zavvarei/Domain-Checker)

## Acknowledgments

- Built with [dnspython](https://www.dnspython.org/) for DNS queries
- WHOIS lookups powered by [python-whois](https://github.com/richardpenman/whois)
- Inspired by the need for accurate domain availability checking

---

**Note**: This tool queries public DNS and WHOIS servers. Always verify availability directly with domain registrars before making purchase decisions.

Made with Python by Shayan Zavvarei


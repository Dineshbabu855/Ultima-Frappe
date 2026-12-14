### Final App
## Customizations Done

1. Customized Warranty Claim to handle repair and replacement based on the product's working condition.
2. Created a Replacement DocType to manage defective and replacement product details.
3. Automated inward and outward stock entries during warranty replacement.
4. Added a dismantling process with manual and BOM-based component selection.
5. Recovered usable components into the spare parts warehouse and moved damaged components to the scrap warehouse.
6. Customized Maintenance Visit to record materials used during repair and update the stock ledger through Material Issue.
7. Used hooks and custom scripts to extend standard ERPNext functionality without modifying core files.

## Files Edited

1. `hooks.py`
2. `replacement_routee.py`
3. `replacement.py`
4. `Maintenance.py`
5. `Maintanace_vist.js`
6. `warranty_button.js`
7. `replacement.js`
final test

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app final_app
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/final_app
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit

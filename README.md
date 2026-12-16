### SMS Gateway

SMS gateway with a provider layer, templates with approval, reply links and order confirmation.

Full user guide: [docs/SMS_GATEWAY_GUIDE.md](docs/SMS_GATEWAY_GUIDE.md)

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO
bench install-app sms_gateway
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/sms_gateway
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit

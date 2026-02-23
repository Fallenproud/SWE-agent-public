# Deployment Guide

This guide explains how to deploy SWE-agent commercially with custom branding.

## Prerequisites

- Docker and Docker Compose installed on the host machine.
- LLM API keys configured (e.g., in `keys.cfg`).

## Configuration

You can customize the branding and links by modifying the environment variables in `docker-compose.yml`:

- `APP_TITLE`: The title of the application.
- `LOGO_URL`: The URL of the logo image. Default is `/static/logo.png` (served from the backend).
- `GITHUB_URL`: The URL for the "GitHub readme" button and issue tracker link.
- `DISCORD_URL`: The URL for the Discord community (if any).
- `FOOTER_TEXT`: The text to display in the footer.
- `DEFAULT_MODEL`: The default model to pre-fill in the configuration.
- `SHOW_HEADER_LINKS`: Whether to show extra links in the header.

## Deployment

1. Build and start the container:

   ```bash
   docker-compose up -d --build
   ```

2. Access the application at `http://localhost:8000`.

## Production Considerations

- **Security**: This deployment exposes the Docker socket to the container, which is necessary for the agent to run but implies security risks. Ensure the host is secure and access is restricted.
- **Authentication**: This setup does not include authentication. It is recommended to place the application behind a reverse proxy (like Nginx) with Basic Auth or OAuth2 Proxy.
- **SSL**: Use a reverse proxy to handle SSL/TLS termination.

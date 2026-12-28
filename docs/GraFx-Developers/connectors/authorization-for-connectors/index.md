# Authorization for Connectors

Connectors support various types of authorization to enable secure integration with external systems. This document outlines the process of adding authorization to a connector and explains the different authorization types available.

## Understanding Authorization

When developing your connector's JavaScript logic, you'll often need to make requests to external APIs. While the `runtime.fetch` method makes this process straightforward, handling API endpoints that require authorization or authentication can be challenging.

Hardcoding tokens directly into the connector code is considered bad practice, as these tokens may be accessible to other administrators in your environment. To address this security concern, the Connector CLI provides five different authorization types:

- Static Header Key
- OAuth 2.0 Client Credentials
- OAuth 2.0 Authorization Code
- OAuth 2.0 Resource Owner Password (Password Grant)
- OAuth 2.0 JWT Bearer Token

When a user first accesses a connector and the code makes a `runtime.fetch` call, CHILI GraFx automatically runs the required authentication workflow. The authentication result is then cached and added to subsequent requests automatically.

## Authorization Limitations

While the Connector Framework supports the most common authorization schemes, it's important to note that completely customizable authorization is not possible. If your specific authorization requirements don't align with the five provided types, you may need to develop a workaround solution.

For example, GraFx Media and CHILI GraFx do not meet the requirements of any of the five provided types. To call the Environment API of the connector's own environment, you can use the [authentication type Chili](#authentication-type-chili). In other cases, you would need to implement an intermediary service that adapts the authorization workflow to work within the Connector Framework.

## Define Supported Authorization Types

Before implementing authorization, you must define the supported authorization types in your `package.json` file. This ensures consistency between your CLI commands and your package configuration.

To do so, add or modify the `supportedAuth` property in your `package.json` file with the types of authentication your connector supports.

Example of a `package.json` supporting Static Header Key and OAuth 2.0 Authorization Code:

```json
{
...
  "config": {
    ...
    "supportedAuth": ["staticKey", "oAuth2AuthorizationCode"]
  }
}
```

## Implement Authorization

To implement authorization in a connector, you need a published connector and the [Connector CLI](/GraFx-Developers/connectors/connector-cli/) tool. Use the following command:

```bash
connector-cli set-auth \
    --connectorId <connector-id> \
    -e <environment> \
    -b <base-url> \
    -au <auth-usage> \
    -at <auth-type> \
    --auth-data-file <path-to-auth-file>
```

<br/>

!!! note "Authorization is Optional"

	  By default, no authorization is applied. This allows you to quickly set up and test a connector without dealing with authentication requirements.

!!! warning "Proxying and Removing a Header"

	  All POST requests made through a connector are automatically proxied through CHILI GraFx servers, regardless of whether authorization is configured. If you include an Authorization header in your request via `runtime.fetch`, that header will be stripped out before it reaches the target API. Please use Static Header Key to set an Authorization header.

### Connector ID (`--connectorId`)

This argument is the ID of your connector published in your CHILI GraFx environment.

To retrieve all connectors and look up your ID, use the following API endpoint (with proper authorization header):

```bash
GET https://{environment}.chili-publish.online/grafx/api/experimental/environment/{environment}/connectors
```

### Environment (`-e`)

This argument expects the environment name that your connector is published in.

### Base URL (`-b`)

This argument expects the base URL for CHILI GraFx API calls, which will be in either of the following formats:

- Production Environments
```
https://{environment}.chili-publish.online/grafx
```

- Sandbox Environment
```
https://{environment}.chili-publish-sandbox.online/grafx
```

!!! tip "Matching Environment"

    Ensure that the environment in your base URL matches the environment passed via the `-e` argument.

### Authorization Usage (`-au`)

This argument expects one of two values that will specify the usage scenario for the authorization.

Expected values:

- **browser**: Connector authentication to use when GraFx Studio is loaded in the browser for editors (e.g., GraFx Studio UI) or when using the SDK.
- **server**: Connector authentication to use when CHILI GraFx servers generate output (e.g., PDF, PNG, GIF).

Therefore, you can define different authorization types for each usage, allowing your connector to use separate authorization methods for browser and server interactions. Of course, you can choose the same authorization type for both usage types.

!!! note "Authorization Always Happens on the Server"

	  It is important to note that all authorization is enforced server-side. This approach ensures that sensitive credentials—such as tokens, API keys, or other authentication data—are never exposed directly to the client. By processing authorization on the server, CHILI GraFx significantly reduces the risk of accidental credential leakage or malicious interception. When authorization is required, client requests do not communicate directly with the target service. Instead, the requests are securely proxied through CHILI GraFx servers, which handle the authorization process on your behalf.

#### Change/Remove Configured Authentication

You can remove or replace configured authentication in two ways:

1. **Override with `set-auth`**: Run `set-auth` again for the same `-au` (`browser` or `server`) with a new authorization type. The new configuration replaces the previous one.
2. **Delete with `delete-auth`**: Run `delete-auth` for the same `-au` to remove the configured authentication completely.

Example command to override existing authentication:

```bash
connector-cli set-auth \
    --connectorId <connector-id> \
    -e <environment> \
    -b <base-url> \
    -au <auth-usage> \
    -at <auth-type> \
    --auth-data-file <path-to-auth-file>
```

Example command to delete configured authentication:

```bash
connector-cli delete-auth \
    --connectorId <connector-id> \
    -e <environment> \
    -b <base-url> \
    -au <auth-usage>
```

### Authorization Type (`-at`)

This argument expects one of the supported types of authorization.

| Auth Type | Reference | Usage Support | Expected Argument Value |
|-----------|-----------|---------------|-------------------------|
| Static Header Key | [MDN - Authorization Header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Authorization) | browser and server | staticKey |
| OAuth 2.0 Client Credentials | [OAuth 2.0 - Client Credentials](https://oauth.net/2/grant-types/client-credentials/) | browser and server | oAuth2ClientCredentials |
| OAuth 2.0 Authorization Code | [OAuth 2.0 - Authorization Code](https://oauth.net/2/grant-types/authorization-code/) | browser | oAuth2AuthorizationCode |
| OAuth 2.0 Resource Owner Password | [OAuth 2.0 - Password Grant](https://oauth.net/2/grant-types/password/) | browser and server | oAuth2ResourceOwnerPassword |
| OAuth 2.0 JWT Bearer Token | [OAuth 2.0 - JWT Bearer Token Flow](https://datatracker.ietf.org/doc/html/rfc7523) | browser and server | oAuth2JwtBearer |

In addition to specifying the authorization type using the `-at` argument, you must also define the supported authorization types in your `package.json` file. See [Define Supported Authorization Types](#define-supported-authorization-types).

!!! warning "Browser Only Support"

    OAuth 2.0 Authorization Code is only supported with browser usage.

<br/>

#### OAuth 2.0 Considerations

1. OAuth 2.0 responses must comply with the [Access Token Response](https://www.oauth.com/oauth2-servers/access-tokens/access-token-response/) format, with the exception that `expires_in` is mandatory.
2. The `grant_type` for OAuth 2.0 types is automatically set as per the specification and cannot be configured.
3. `access_token` and `refresh_token` are cached internally for OAuth 2.0 types. For OAuth 2.0 Authorization Code you can clear your own cached session — see [Signing out of an OAuth 2.0 Authorization Code session](#signing-out-of-an-oauth-20-authorization-code-session). For the other OAuth 2.0 types there is no way to reset them without deleting the connector.
4. OAuth 2.0 Authorization Code is user-specific and not useful with an Integration User (used outside CHILI GraFx).
5. OAuth 2.0 Authorization Code is limited to "browser" usage, which may restrict its applicability in certain scenarios.

#### Signing Out of an OAuth 2.0 Authorization Code Session

Because OAuth 2.0 Authorization Code authorizes each user individually, every user builds up their own authorization session for a connector. To end your own session, call:

```
POST /api/v1/environment/{environment}/connectors/{connectorId}/auth/oauth-authorization-code/logout
```

The next time you access the connector, the sign-in flow runs again. Use this when you want to connect as a different account in the external system, or when a session no longer works and you want to re-authorize from scratch.

Note the following:

- The session is resolved from the access token, so the call only ends the session of the user making it. Other users of the same connector are unaffected, and you cannot sign out on someone else's behalf.
- Any user with access to the environment can call the endpoint, but a user token is required — Integration (machine-to-machine) tokens are rejected, since these sessions belong to a person rather than to an integration.

### Authorization Data File Requirements (`--auth-data-file`)

Each authorization type requires a specific JSON schema. The `grant_type` for OAuth 2.0 types is predefined by the specifications.

#### Static Header Key
```typescript
{
  "key": string,  // HTTP header name
  "value": string // HTTP header value
}
```

#### OAuth 2.0 Client Credentials
```typescript
{
  "clientId": string,     // OAuth 2.0 app client ID
  "clientSecret": string, // OAuth 2.0 app client secret
  "scope": string,        // OAuth 2.0 app scope. Optional
  "tokenEndpoint": string // OAuth 2.0 app token endpoint URL
}
```

#### OAuth 2.0 Authorization Code
```typescript
{
  "clientId": string, // OAuth 2.0 app client ID
  "clientSecret": string, // OAuth 2.0 app client secret
  "scope": string, // OAuth 2.0 app scope. Optional
  "authorizationServerMetadata": {
    "authorization_endpoint": string, // OAuth 2.0 app authorization endpoint URL
    "token_endpoint": string, // OAuth 2.0 app token endpoint URL
    "token_endpoint_auth_methods_supported": ["client_secret_basic", "client_secret_post"] // The way in which "clientId" and "clientSecret" are sent in HTTP requests
  },
  "specCustomization": {
    "codeParameterName": string, // Name of the "code" parameter sent in HTTP requests. Optional, default "code"
    "requestContentType": "applicationJson" | "formUrlEncoded" // Defines which HTTP Content-Type will be used for the request. Optional, default "formUrlEncoded"
  }
}
```

#### OAuth 2.0 Resource Owner Password
```typescript
{
  "clientId": string, // OAuth 2.0 app client ID
  "clientSecret": string, // OAuth 2.0 app client secret
  "scope": string, // OAuth 2.0 app scope. Optional
  "username": string, // User with access to the OAuth 2.0 app
  "password": string, // Password of the user
  "bodyFormat": "applicationJson" | "formUrlEncoded", // Defines which HTTP Content-Type will be used for the token request. Optional, default "formUrlEncoded"
  "tokenEndpoint": string // OAuth 2.0 app token endpoint URL
}
```

#### OAuth 2.0 JWT Bearer Token

Depends on the connector definition

## Authentication Type Chili

The authentication type **Chili** lets a custom connector call the Environment API of its own environment. It isn't one of the five types of the Connector CLI, and you can't select it in the connector settings. You can only set it through the Environment API:

```http
PUT /api/experimental/environment/{environment}/connectors/{connectorId}/auth/chili
```

**What the connector can call**

- Only the Environment API of its own environment, at the platform address: `https://{environment}.chili-publish.online/grafx/api/...`, or `https://{environment}.chili-publish-sandbox.online/grafx/api/...` for a sandbox environment.
- Not another environment, another GraFx product, an external system, or your own domain name for the environment.
- The path can't contain an encoded slash, backslash, or percent sign. Send such values in the query.

Other calls get the error 400 "The requested domain is not allowed for this connector." For an external system, use one of the five types above.

**Set the allowed domains first**

Every allowed domain of the connector must be the platform address of its environment, such as `{environment}.chili-publish.online`, or the wildcard `*.chili-publish.online`. For a sandbox environment, use `{environment}.chili-publish-sandbox.online` or `*.chili-publish-sandbox.online`. Otherwise, the settings aren't saved, and you get the error 400 "A connector with the authentication type 'Chili' can only have the domain of its own environment as allowed domain."

## Example: Setting Multiple Authorization Types

This example demonstrates how to set up a connector with different authorization types for server and browser interactions. In this scenario, we'll use OAuth 2.0 Client Credentials for server interactions and OAuth 2.0 Authorization Code for browser interactions.

### Step 1: Prepare Authorization Data Files

First, create two JSON files with the necessary authorization data:

#### OAuth 2.0 Client Credentials JSON
```json title="oauth-client-credentials.json"
{
  "clientId": "abc123xyz789",
  "clientSecret": "s3cr3tk3y",
  "scope": "read write",
  "tokenEndpoint": "https://oauth.example.com/token"
}
```

#### OAuth 2.0 Authorization Code JSON
```json title="oauth-authorization-code.json"
{
  "clientId": "client123id",
  "clientSecret": "client123secret",
  "scope": "openid profile",
  "authorizationServerMetadata": {
    "authorization_endpoint": "https://oauth.example.com/authorize",
    "token_endpoint": "https://oauth.example.com/token",
    "token_endpoint_auth_methods_supported": ["client_secret_basic", "client_secret_post"]
  },
  "specCustomization": {
    "codeParameterName": "authCode",
    "requestContentType": "formUrlEncoded"
  }
}
```

### Step 2: Update package.json

Ensure that your `package.json` file includes both authorization types in the `supportedAuth` array:

```json
{
  "config": {
    "supportedAuth": ["oAuth2ClientCredentials", "oAuth2AuthorizationCode"]
  }
}
```

### Step 3: Set Authorization for Server Interactions

Use the following command to set OAuth 2.0 Client Credentials for server interactions:

```bash
connector-cli set-auth \
    --connectorId your-connector-id \
    -e example \
    -b https://example.chili-publish.online/grafx \
    -au server \
    -at oAuth2ClientCredentials \
    --auth-data-file path/to/oauth-client-credentials.json
```

### Step 4: Set Authorization for Browser Interactions

Use the following command to set OAuth 2.0 Authorization Code for browser interactions:

```bash
connector-cli set-auth \
    --connectorId your-connector-id \
    -e example \
    -b https://example.chili-publish.online/grafx \
    -au browser \
    -at oAuth2AuthorizationCode \
    --auth-data-file path/to/oauth-authorization-code.json
```

By following these steps, we've configured our connector to use OAuth 2.0 Client Credentials for server-side interactions and OAuth 2.0 Authorization Code for browser-based interactions. This setup allows for secure communication with external APIs in both scenarios.
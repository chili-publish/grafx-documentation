# Add Uploads To Your Connector

A media connector can let end users upload their own images through an image variable. When the template designer turns on **Allow Upload** for that variable, Studio checks each file the end user picks, stages it in your environment, and passes it to your connector's `upload()` method. Your connector stores the file in your asset service and returns it as a media item. Studio then loads that item through `detail()` and `download()`, like an image the end user browsed to.

This guide adds uploads to a [working media connector](/GraFx-Developers/connectors/media-connector/build-a-simple-media-connector/).

## Requirements

- [Connector CLI](/GraFx-Developers/connectors/connector-cli/) tool
- Environment Admin user with a Template Designer license
- A media connector published in your environment, for example from the [Build a Simple Media Connector](/GraFx-Developers/connectors/media-connector/build-a-simple-media-connector/) tutorial
- An asset service with an API that accepts file uploads

## Implement uploads

Import `Connector` and `Media` from `@chili-publish/studio-connectors`. Add `Media.MediaConnectorUpload` to your class's `implements` list to type-check `upload()`. In `getCapabilities()`, keep your existing capabilities and add `upload: true`. The image variable shows the **Upload** settings only for connectors that report this capability.

This example uses an illustrative asset API that accepts one file per multipart request and returns JSON with the created asset's `id`. Replace the URL, request fields, and response mapping with those of your service.

Both `detail()` and `download()` must resolve asset IDs from `query()` and `upload()`. If you started from the simple media connector tutorial, update `query()`, `detail()`, and `download()` to use your asset service so each asset keeps the same ID across methods.

```typescript
getCapabilities(): Media.MediaConnectorCapabilities {
  return {
    query: true,
    detail: true,
    filtering: false,
    metadata: false,
    upload: true,
  };
}

async upload(
  files: Connector.FilePointer[],
  _context: Connector.Dictionary
): Promise<Media.Media[]> {
  const results = await Promise.allSettled(
    files.map(async (file): Promise<Media.Media> => {
      const formData = new StudioFormData();
      formData.append('file', file);

      const response = await this.runtime.fetch('https://assets.example.com/uploads', {
        method: 'POST',
        body: formData.toJSON(),
      });

      if (!response.ok) {
        throw new ConnectorHttpError(response.status, `Upload failed: ${response.statusText}`);
      }

      const asset = JSON.parse(response.text) as { id: string };
      return {
        id: asset.id,
        name: file.name,
        relativePath: '/',
        type: 0,
        metaData: {},
      };
    })
  );

  return results.map((result) => {
    if (result.status === 'rejected') {
      throw result.reason;
    }

    return result.value;
  });
}
```

`StudioFormData` and `ConnectorHttpError` are provided by the connector runtime. The example returns one media item per file, with `type: 0` for a file and `relativePath: '/'` for a flat asset library.

The example waits for all requests to settle before reporting a failure. Some files may already be stored. If your service supports idempotency keys, reuse the same per-file key on retry. For uncertain outcomes such as timeouts, check which files the service stored before retrying.

## File types and size limits

Studio checks each file before it calls `upload()`, so your connector only receives files that meet these rules:

- **File types.** JPEG (JPG), PNG and TIFF.
- **File size.** About 1 GB per file. Your asset service may apply a lower limit.
- **Dimensions.** At least the minimum width and height set on the image variable, if the template designer set them.

## Add optional settings

If your service needs settings from the template designer, declare them in `getConfigurationOptions()`. Use `context: ['upload']` for **Upload Options**, `context: ['query']` for **Browse Options**, or `context: ['query', 'upload']` to show the option in both.

```typescript
getConfigurationOptions(): Connector.ConnectorConfigValue[] {
  return [
    { name: 'assetLabel', displayName: 'Asset Label', type: 'text', context: ['upload'] },
    { name: 'searchFilter', displayName: 'Search Filter', type: 'text', context: ['query'] },
    { name: 'collectionId', displayName: 'Collection ID', type: 'text', context: ['query', 'upload'] },
  ];
}
```

In `upload()`, rename `_context` to `context` and read settings by their `name`. For example, if your API accepts the collection ID as a form field, add this after appending the file.

```typescript
const collectionId = context['collectionId'];
if (typeof collectionId === 'string' && collectionId.trim()) {
  formData.append('collectionId', collectionId.trim());
}
```

## Verify the upload in GraFx Studio

1. Build and republish your existing connector in the test environment using the [Connector CLI](/GraFx-Developers/connectors/connector-cli/). Pass its ID with `--connectorId` and include the hostnames your connector calls in `--proxyOption.allowedDomains`.
2. Select your connector for an [image variable](/GraFx-Studio/guides/template-variables/image/#connector-settings) and enable **Allow Upload**. Fill in any options your connector exposes.
3. Upload an image in the end-user view. Verify that your service stores the file and Studio displays it in the linked image frame.

## Example: the GraFx Media connector

The GraFx Media example connector in the [studio-connector-framework](https://github.com/chili-publish/studio-connector-framework) repository implements uploads against the GraFx Environment API. It reads an `uploadFolder` setting, defaults to `/Upload`, and posts each file to the `/media` endpoint with the folder path and file name.

- [Upload method](https://github.com/chili-publish/studio-connector-framework/blob/a37f089d9a1e55c89a8753589e08e60b71a87ea0/src/connectors/grafx-media-example/connector.ts#L193-L231)
- [Folder handling](https://github.com/chili-publish/studio-connector-framework/blob/a37f089d9a1e55c89a8753589e08e60b71a87ea0/src/connectors/grafx-media-example/lib/path.ts#L28-L35)

## Next Steps

1. Review the [Media Connector Fundamentals](/GraFx-Developers/connectors/media-connector/media-connector-fundamentals/) for the other connector methods and their return formats.
2. Review [Authorization for Connectors](/GraFx-Developers/connectors/authorization-for-connectors/) if your asset service requires authentication.

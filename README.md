# OpenDP Educational Resources

This repo holds the source for the [OpenDP Educational Resources page](https://learning.opendp.org/).

## Develop

For local development:

```
$ pip install uv
$ uv sync --dev
$ uv run make html
```

The site can then be previewed at `build/html/index.html`.
When PRs are merged, the site is automatically updated.

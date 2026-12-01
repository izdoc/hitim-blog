# Getting started with the Wiki

Tim’s Wiki articles are written in **Markdown** and stored in the `hitim-blog` repository.

## Add a new article

1. Create a `.md` file in `wiki/`, for example `wiki/dotnet/dependency-injection.md`.
2. Start with a title, such as `# Dependency Injection in .NET`.
3. Write the article and commit it to `main`.
4. GitHub Actions rebuilds the website and adds the article to **Wiki**.

This example will be available at `/hitim-blog/wiki/dotnet/dependency-injection/`.

## Supported formatting

- Headings, lists, links and images.
- Markdown tables.
- Fenced code blocks with a language name.
- An automatic table of contents using `[TOC]`.

```csharp
public interface IWikiService
{
    string GetArticle(string slug);
}
```

## Links between articles

Use a relative path to the Markdown file, such as `[Next article](dotnet/dependency-injection.md)`. The build script converts it to the article’s website address.

To publish existing Wiki articles, copy their Markdown files into `wiki/` and keep their folder structure.

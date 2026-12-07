# GSC Regex — Sample

## Input
> "I need a regex filter for GSC to see all blog posts but exclude the main blog
> index page. Our blog URLs look like brewcraft.example.com/blog/[slug]"

## Expected output

### Pattern
```
/blog/.+
```

### Explanation
- `/blog/` matches the blog path prefix
- `.+` requires at least one character after `/blog/`, which excludes `/blog/`
  itself (the index page) while matching `/blog/best-pour-over-method`,
  `/blog/cold-brew-guide`, etc.

### RE2 notes
- This uses basic RE2 syntax — no lookaheads needed
- GSC matches against the full URL, and regex is partial match by default
- The pattern is case-insensitive in GSC

### Gotcha
If blog posts have trailing slashes (`/blog/post-name/`), this pattern still
matches. If the blog index also has a trailing slash (`/blog/`), it will also
match `/blog/` — in that case, use `/blog/.{2,}` to require at least 2
characters after `/blog/`.

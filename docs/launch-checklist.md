# Website launch and SEO checklist

- [ ] Verify the production homepage and all service and insight pages.
- [ ] Confirm canonical URLs and sitemap use the final production domain.
- [ ] Verify robots.txt and sitemap.xml over HTTPS.
- [ ] Activate FormSubmit from the business inbox and test inquiry delivery.
- [ ] Verify privacy notice accurately identifies hosting and form processors.
- [ ] Verify Google Search Console and submit the sitemap.
- [ ] Verify Bing Webmaster Tools.
- [ ] Configure GA4 only after confirming the measurement ID and privacy requirements.
- [ ] Test mobile navigation, keyboard accessibility, and Core Web Vitals.
- [ ] Confirm commercial-compatible hosting and custom domain before production launch.

Build locally with `RENDER_EXTERNAL_URL=https://your-production-domain.example python3 build_render.py`. Publish `dist/`, not `site/`. Do not commit credentials.

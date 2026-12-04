# InfinityFree deployment runbook

1. Sign into or create a free InfinityFree account personally. Keep credentials
   outside the project. Create a free hosting account and subdomain. Buy nothing.
2. Confirm content and Kazakh translations. Resolve open_items in profile.json
   only after actual answers, set approved=true and the real public HTTPS site_url,
   build with --release and test. The URL enables absolute language metadata.
3. Upload only the contents of site/ to the subdomain's web root (usually htdocs),
   including assets/, en/, kk/, .htaccess and 404.html. Keep relative paths intact.
4. Enable the free SSL certificate using the host's current instructions. Wait
   for real DNS/certificate activation. Open the actual HTTPS URL.
5. Repeat navigation, language, asset, mobile and contact checks on that URL.
   Verify the host serves 404.html for an unknown path. Confirm .htaccess support
   and record actual hosting limitations. Never call local HTTP results HTTPS proof.
6. Record the public URL, launch date, source commit and screenshots. Tag the
   verified commit as the submitted release and preserve a source archive.
7. Fill 04_Demo.txt, report launch evidence and final 400–600-word reflection.
   Confirm all five required submission items open before submitting.

No test credentials are needed because there is no login. Do not submit personal
hosting, email, Git or repository passwords. The current site is a local draft.

2026-04-30 08:32:16.326 
Warning: the config option 'server.enableCORS=false' is not compatible with
'server.enableXsrfProtection=true'.
As a result, 'server.enableCORS' is being overridden to 'true'.

More information:
In order to protect against CSRF attacks, we send a cookie with each request.
To do so, we must specify allowable origins, which places a restriction on
cross-origin resource sharing.

If cross origin resource sharing is required, please disable server.enableXsrfProtection.
            

Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.

2026-04-30 08:32:17.836 Uvicorn server started on 0.0.0.0:80

  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:80
  Network URL: http://172.28.0.12:80
  External URL: http://34.105.97.179:80


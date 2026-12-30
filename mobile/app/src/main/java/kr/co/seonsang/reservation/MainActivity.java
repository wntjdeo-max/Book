package kr.co.seonsang.reservation;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
  private WebView view;

  @Override
  public void onCreate(Bundle state) {
    super.onCreate(state);
    view = new WebView(this);
    WebSettings s = view.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true);
    s.setAllowFileAccess(false);
    s.setAllowContentAccess(false);
    s.setSupportMultipleWindows(false);

    view.setWebViewClient(new WebViewClient() {
      @Override
      public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        String scheme = u.getScheme();
        String path = u.getPath();
        if ("file".equals(scheme) && "/android_asset/index.html".equals(path)) {
          return false;
        }
        if ("https".equals(scheme)) {
          Intent intent = new Intent(Intent.ACTION_VIEW, u);
          try {
            startActivity(intent);
          } catch (Exception ignored) {
          }
          return true;
        }
        return true;
      }
    });

    setContentView(view);
    if (state != null) {
      view.restoreState(state);
    } else {
      view.loadUrl("file:///android_asset/index.html");
    }
  }

  @Override
  protected void onSaveInstanceState(Bundle outState) {
    super.onSaveInstanceState(outState);
    if (view != null) {
      view.saveState(outState);
    }
  }

  @Override
  public void onBackPressed() {
    if (view != null && view.canGoBack()) {
      view.goBack();
    } else {
      super.onBackPressed();
    }
  }
}

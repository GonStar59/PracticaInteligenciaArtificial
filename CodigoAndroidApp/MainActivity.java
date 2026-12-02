package com.example.metrorrey;

import android.graphics.Color;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;

public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        WindowCompat.setDecorFitsSystemWindows(getWindow(), true);

        setContentView(R.layout.activity_main);

        WebView miWebView = findViewById(R.id.miWebView);

        WebSettings configuration = miWebView.getSettings();

        configuration.setJavaScriptEnabled(true);
        configuration.setDomStorageEnabled(true);

        miWebView.setWebViewClient(new WebViewClient());

        miWebView.loadUrl("https://metromonterrey.streamlit.app");


    }
}
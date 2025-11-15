package com.example.builder.landingbuilder.service;

import java.util.Map;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

/**
 * Сервис для публикации сгенерированного HTML/CSS через Node-микросервис
 * на GitHub Pages.
 */
@Service
public class SitePublishService {

    @Value("${publisher.url}")
    private String publisherUrl; // например: http://localhost:3000/publish-site

    /**
     * Отправляет HTML+CSS в Node-публикатор и возвращает публичный URL.
     */
    public String publishSite(String html, String css, String siteName) {
        RestTemplate restTemplate = new RestTemplate();

        Map<String, Object> body = Map.of(
                "htmlContent", html,
                "cssContent", css != null ? css : "",
                "siteName", siteName
        );

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);

        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);

        ResponseEntity<Map> response = restTemplate.exchange(
                publisherUrl,
                HttpMethod.POST,
                entity,
                Map.class
        );

        if (!response.getStatusCode().is2xxSuccessful() || response.getBody() == null) {
            throw new RuntimeException("Publisher service returned status: " + response.getStatusCode());
        }

        @SuppressWarnings("unchecked")
        Map<String, Object> respBody = response.getBody();

        // success может быть, а может и не быть — не делаем его строго обязательным
        boolean success = true;
        Object successObj = respBody.get("success");
        if (successObj instanceof Boolean b) {
            success = b;
        } else if (successObj instanceof String s) {
            success = Boolean.parseBoolean(s);
        }

        if (!success) {
            Object err = respBody.getOrDefault("error", "unknown error");
            throw new RuntimeException("Publisher service reported failure: " + err);
        }

        // Пытаемся вытащить URL по нескольким ключам
        Object urlObj = respBody.get("url");
        if (!(urlObj instanceof String) || ((String) urlObj).isBlank()) {
            urlObj = respBody.get("siteUrl");
        }
        if (!(urlObj instanceof String) || ((String) urlObj).isBlank()) {
            urlObj = respBody.get("publishedUrl");
        }

        if (urlObj instanceof String url && !url.isBlank()) {
            return url;
        }

        throw new RuntimeException("Publisher service did not return url");
    }
}

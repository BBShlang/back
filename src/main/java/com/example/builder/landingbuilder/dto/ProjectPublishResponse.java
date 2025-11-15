package com.example.builder.landingbuilder.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

/**
 * Ответ на публикацию проекта.
 * Бэкенд возвращает сгенерированные HTML/CSS и публичный URL на GitHub Pages.
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
public class ProjectPublishResponse {

    private String status;  // "ok"
    private String html;    // готовый HTML лендинга
    private String css;     // готовый CSS (может быть пустой строкой)
    private String url;     // публичный URL на GitHub Pages
}

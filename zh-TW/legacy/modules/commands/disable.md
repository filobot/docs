# Disable commands

本指南介紹 Filo 的舊版本。

## 關於本模組 {#about-the-module}

This module will allow you to disable Filo commands for all members of the server (including you).

> The documentation for this module is out of date. See an updated version by **[clicking here](../commands.md)**.

## Getting Started {#getting-started}

在繼續之前，您必須考慮一系列可能影響您執行的任何操作因素:

- Filo 需要要此項基礎權限: `VIEW_CHANNEL`.

- 在執行本主題的指令前，你需要此項權限： `ADMINISTRATOR`.

## 停用指令的步驟 {#steps-to-disable-a-command}

### 步驟 1: 停用指令 {#step-1-disable-a-command}

如果要 停用指令 ，您必須執行以下指令：/commands disable `target:Command` `value:<指令>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /commands disable `taarget:Command` `value:ping`.

## 啟用指令的步驟 {#steps-to-enable-a-command}

### 步驟 1: 啟用指令 {#step-1-enable-a-command}

如果要 啟用指令 ，您必須執行以下指令：/commands enable `target:Command` `value:<指令>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /commands enable `target:Command` `value:ping`.

## Steps to disable a category of commands {#steps-to-disable-a-category-of-commands}

### 步驟 1: Disable a category of commands {#step-1-disable-a-category-of-commands}

如果要 disable a category of commands ，您必須執行以下指令：/commands disable `target:Category` `value:<Category>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /commands disable `taarget:Category` `value:Core`.

## Steps to enable a category of commands {#steps-to-enable-a-category-of-commands}

### 步驟 1: Enable a category of commands {#step-1-enable-a-category-of-commands}

如果要 enable a category of commands ，您必須執行以下指令：/commands enable `target:Category` `value:<Category>`.

> 當您在打指令時，請勿包含 `<>`.

**範例**: /commands enable `target:Category` `value:Core`.

## 重置模組的步驟 {#steps-to-reset-module-settings}

### 步驟 1: 重置模組 {#step-1-reset-the-module-settings}

如果要 重置模組 ，您必須執行以下指令：/commands reset.

**範例**: /commands reset.

"""Einrichtung über die Oberfläche: IP-Adresse, bei Bedarf Zertifikat laden."""
from __future__ import annotations

import asyncio
import os
import ssl
from typing import Any

import aiohttp
import voluptuous as vol
from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
)
from homeassistant.const import CONF_HOST
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import SrX40aClient, SrX40aError, create_ssl_context
from .const import (
    CERT_DOWNLOAD_URLS,
    CERT_REPO_URL,
    CONF_EXTRA_ENTITIES,
    DOMAIN,
    USER_CERT_FILENAME,
    find_certificate,
)


def _write_certificate(path: str, text: str) -> None:
    """Zertifikat nur für den Besitzer lesbar speichern (blockierend)."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as file:
        file.write(text)


class SrX40aConfigFlow(ConfigFlow, domain=DOMAIN):
    """Config Flow."""

    VERSION = 1

    def __init__(self) -> None:
        self._host = ""

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> SrX40aOptionsFlow:
        """Optionen anbieten."""
        return SrX40aOptionsFlow()

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """IP-Adresse abfragen."""
        if user_input is None:
            return self._show_user_form({})
        self._host = user_input[CONF_HOST].strip()
        if await self.hass.async_add_executor_job(find_certificate, self.hass) is None:
            return await self.async_step_certificate()
        return await self._async_connect()

    async def async_step_certificate(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Zertifikat fehlt: auf Wunsch aus dem öffentlichen Repository laden."""
        errors: dict[str, str] = {}
        if user_input is not None:
            if await self._async_download_certificate():
                return await self._async_connect()
            errors["base"] = "download_failed"
        return self.async_show_form(
            step_id="certificate",
            data_schema=vol.Schema({}),
            errors=errors,
            description_placeholders={
                "repo": CERT_REPO_URL,
                "filename": USER_CERT_FILENAME,
            },
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """IP-Adresse einer bestehenden Soundbar ändern."""
        entry = self._get_reconfigure_entry()
        errors: dict[str, str] = {}
        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            info, error = await self._async_check(host)
            if info is None:
                errors["base"] = error or "cannot_connect"
            else:
                await self.async_set_unique_id(_unique_id(info, host))
                self._abort_if_unique_id_mismatch(reason="wrong_device")
                return self.async_update_reload_and_abort(
                    entry, data_updates={CONF_HOST: host}
                )
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema(
                {vol.Required(CONF_HOST, default=entry.data[CONF_HOST]): str}
            ),
            errors=errors,
        )

    async def _async_download_certificate(self) -> bool:
        """Zertifikat von der ersten erreichbaren Adresse laden und speichern."""
        session = async_get_clientsession(self.hass)
        for url in CERT_DOWNLOAD_URLS:
            try:
                async with session.get(
                    url, timeout=aiohttp.ClientTimeout(total=15)
                ) as resp:
                    if resp.status != 200:
                        continue
                    text = await resp.text()
            except (aiohttp.ClientError, asyncio.TimeoutError):
                continue
            if "BEGIN CERTIFICATE" not in text or "PRIVATE KEY" not in text:
                continue
            path = self.hass.config.path(USER_CERT_FILENAME)
            try:
                await self.hass.async_add_executor_job(_write_certificate, path, text)
            except OSError:
                return False
            return True
        return False

    async def _async_check(
        self, host: str
    ) -> tuple[dict[str, Any] | None, str | None]:
        """Zertifikat und Verbindung prüfen. Gibt (Geräteinfo, Fehlerschlüssel) zurück."""
        cert = await self.hass.async_add_executor_job(find_certificate, self.hass)
        if cert is None:
            return None, "no_certificate"
        try:
            ssl_context = await self.hass.async_add_executor_job(
                create_ssl_context, cert
            )
        except (ssl.SSLError, OSError):
            return None, "invalid_certificate"
        client = SrX40aClient(host, ssl_context)
        try:
            info = await client.get_info()
            await client.get_state()
        except SrX40aError:
            return None, "cannot_connect"
        finally:
            await client.close()
        return info, None

    async def _async_connect(self) -> ConfigFlowResult:
        """Verbindung prüfen und Eintrag anlegen."""
        info, error = await self._async_check(self._host)
        if info is None:
            return self._show_user_form({"base": error or "cannot_connect"})
        await self.async_set_unique_id(_unique_id(info, self._host))
        self._abort_if_unique_id_configured(updates={CONF_HOST: self._host})
        return self.async_create_entry(
            title=info.get("name") or "Yamaha SR-X40A", data={CONF_HOST: self._host}
        )

    def _show_user_form(self, errors: dict[str, str]) -> ConfigFlowResult:
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({vol.Required(CONF_HOST, default=self._host): str}),
            errors=errors,
        )


def _unique_id(info: dict[str, Any], host: str) -> str:
    """Eindeutige Kennung der Soundbar: UUID, sonst MAC, sonst IP."""
    return str(info.get("uuid") or info.get("mac") or host)


class SrX40aOptionsFlow(OptionsFlow):
    """Optionen: einfache Zusatz-Entities."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Option abfragen."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        current = self.config_entry.options.get(CONF_EXTRA_ENTITIES, False)
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {vol.Required(CONF_EXTRA_ENTITIES, default=current): bool}
            ),
        )

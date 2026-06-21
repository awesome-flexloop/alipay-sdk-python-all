#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChatExtraParams(AlipayModel):
    agent_ext_info: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    entrance: Optional[str] = None
    from_source: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    phone_no: Optional[str] = None
    plugin_env: Optional[str] = None

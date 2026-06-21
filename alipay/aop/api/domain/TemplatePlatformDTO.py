#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplatePlatformDTO(AlipayModel):
    biz_from_bu: Optional[str] = None
    biz_from_platform: Optional[str] = None
    biz_from_scene: Optional[str] = None
    channel_id: Optional[str] = None
    web_service_url: Optional[str] = None

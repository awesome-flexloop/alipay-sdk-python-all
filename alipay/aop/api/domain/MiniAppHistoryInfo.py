#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppHistoryInfo(AlipayModel):
    ext_info: Optional[str] = None
    icon_url: Optional[str] = None
    link: Optional[str] = None
    mini_app_id: Optional[str] = None
    name: Optional[str] = None
    slogan: Optional[str] = None

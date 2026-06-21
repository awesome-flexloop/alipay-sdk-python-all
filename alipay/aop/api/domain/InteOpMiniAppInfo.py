#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteOpMiniAppInfo(AlipayModel):
    mini_app_id: Optional[str] = None
    mini_app_name: Optional[str] = None
    mini_app_screenshot: Optional[str] = None

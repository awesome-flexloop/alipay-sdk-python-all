#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BindedMiniAppInfo(AlipayModel):
    dev_name: Optional[str] = None
    locked_version: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_logo: Optional[str] = None
    mini_app_name: Optional[str] = None
    mini_app_slogan: Optional[str] = None
    online: Optional[str] = None
    online_version: Optional[str] = None
    support_ampe: Optional[str] = None

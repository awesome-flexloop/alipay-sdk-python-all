#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WatchAppInfo(AlipayModel):
    app_name: Optional[str] = None
    app_status_code: Optional[str] = None
    app_status_desc: Optional[str] = None

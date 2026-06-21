#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotWifiSetModel(AlipayModel):
    biz_tid: Optional[str] = None
    pwd: Optional[str] = None
    ssid: Optional[str] = None

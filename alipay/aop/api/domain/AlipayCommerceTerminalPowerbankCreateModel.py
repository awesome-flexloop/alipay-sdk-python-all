#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTerminalPowerbankCreateModel(AlipayModel):
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    proxy_id: Optional[str] = None
    sn: Optional[str] = None

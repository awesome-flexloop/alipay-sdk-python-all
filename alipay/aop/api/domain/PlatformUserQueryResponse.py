#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlatformUserQueryResponse(AlipayModel):
    cid: Optional[str] = None
    cloud_provider: Optional[str] = None
    customer_name: Optional[str] = None
    passport_id: Optional[str] = None
    platform_id: Optional[str] = None
    sale_channel: Optional[str] = None

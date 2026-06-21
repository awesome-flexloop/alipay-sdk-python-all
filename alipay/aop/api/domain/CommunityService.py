#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityService(AlipayModel):
    billkey_url: Optional[str] = None
    daily_end: Optional[str] = None
    daily_start: Optional[str] = None
    out_bill_url: Optional[str] = None
    service_type: Optional[str] = None

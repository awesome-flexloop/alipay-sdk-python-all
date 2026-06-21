#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketInfo(AlipayModel):
    activity_icon: Optional[str] = None
    activity_id: Optional[str] = None
    activity_record: Optional[str] = None
    activity_url: Optional[str] = None
    effective_end: Optional[str] = None
    effective_start: Optional[str] = None
    last_platform: Optional[str] = None
    last_store_id: Optional[str] = None
    priority_booth: Optional[str] = None
    status: Optional[str] = None

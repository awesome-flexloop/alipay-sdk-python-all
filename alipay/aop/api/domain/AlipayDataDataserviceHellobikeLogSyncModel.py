#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceHellobikeLogSyncModel(AlipayModel):
    action_type: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    pay_price_cent: Optional[str] = None
    pay_tool: Optional[str] = None
    trace_id: Optional[str] = None
    user_id: Optional[str] = None

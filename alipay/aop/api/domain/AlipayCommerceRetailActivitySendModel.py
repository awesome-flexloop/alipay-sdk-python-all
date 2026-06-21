#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailActivitySendModel(AlipayModel):
    biz_no: Optional[str] = None
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    open_id: Optional[str] = None
    prize_id: Optional[str] = None
    retail_activity_id: Optional[str] = None
    user_id: Optional[str] = None

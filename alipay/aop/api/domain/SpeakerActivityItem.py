#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpeakerActivityItem(AlipayModel):
    biz_touch_active_time: Optional[str] = None
    coop_mode: Optional[str] = None
    device_sn: Optional[str] = None
    first_bind_time: Optional[str] = None
    last_bind_merchant_id: Optional[str] = None
    supplier_id: Optional[str] = None
    tag_id: Optional[str] = None

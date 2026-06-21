#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderBroadcastQueryModel(AlipayModel):
    bind_end_date: Optional[str] = None
    bind_start_date: Optional[str] = None
    biz_active_end_time: Optional[str] = None
    biz_active_start_time: Optional[str] = None
    biz_touch_active_end_time: Optional[str] = None
    biz_touch_active_start_time: Optional[str] = None
    end_date: Optional[str] = None
    smid: Optional[str] = None

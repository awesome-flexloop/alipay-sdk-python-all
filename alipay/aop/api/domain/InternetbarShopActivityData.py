#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InternetbarShopActivityData(AlipayModel):
    active_device_count: Optional[str] = None
    apply_device_count: Optional[str] = None
    biz_date: Optional[str] = None
    daily_active_device_count: Optional[str] = None
    device_1_day_pv: Optional[str] = None
    device_30_day_avg_pv: Optional[str] = None
    device_30_day_uv: Optional[str] = None
    device_dau: Optional[str] = None
    last_30_day_active_device_count: Optional[str] = None
    shop_code: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None

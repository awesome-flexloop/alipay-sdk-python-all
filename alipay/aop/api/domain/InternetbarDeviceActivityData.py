#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InternetbarDeviceActivityData(AlipayModel):
    awake_app: Optional[str] = None
    biz_date: Optional[str] = None
    device_dau: Optional[str] = None
    device_pv: Optional[str] = None
    shop_code: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    tag_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HomeNormalApiContent(AlipayModel):
    delivery_time: Optional[str] = None
    detail_url: Optional[str] = None
    is_scan: Optional[str] = None
    merchant_address: Optional[str] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    order_url: Optional[str] = None
    queue_code: Optional[str] = None
    queue_num: Optional[str] = None
    queue_way: Optional[str] = None
    shop_id: Optional[str] = None

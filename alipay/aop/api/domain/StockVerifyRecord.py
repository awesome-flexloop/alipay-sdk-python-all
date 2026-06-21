#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockVerifyRecord(AlipayModel):
    diff_count: Optional[str] = None
    diff_offline_amt: Optional[str] = None
    diff_online_amt: Optional[str] = None
    offline_miss_count: Optional[str] = None
    offline_miss_online_amt: Optional[str] = None
    online_miss_count: Optional[str] = None
    online_miss_offline_amt: Optional[str] = None
    success_amt: Optional[str] = None
    success_count: Optional[str] = None
    verify_date: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantActivityVoucherInfo(AlipayModel):
    logo: Optional[str] = None
    sub_title: Optional[str] = None
    user_introductions: Optional[str] = None
    valid_days_range_from: Optional[str] = None
    valid_days_range_to: Optional[str] = None
    valid_time_range_from: Optional[str] = None
    valid_time_range_to: Optional[str] = None
    valid_time_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExchangeVoucherValueInfo(AlipayModel):
    change_count: Optional[str] = None
    product_img_url: Optional[str] = None
    product_name: Optional[str] = None
    remain_count: Optional[str] = None
    total_count: Optional[str] = None
    used_count: Optional[str] = None

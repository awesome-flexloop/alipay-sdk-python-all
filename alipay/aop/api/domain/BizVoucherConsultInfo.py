#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizVoucherConsultInfo(AlipayModel):
    active_time: Optional[str] = None
    biz_logo: Optional[str] = None
    expire_time: Optional[str] = None
    optimal: Optional[str] = None
    promo_text: Optional[str] = None
    promo_type: Optional[str] = None
    use_threshold_text: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_link_url: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_value: Optional[str] = None

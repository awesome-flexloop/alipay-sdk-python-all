#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherTemplate import VoucherTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingActivityInfo(AlipayModel):
    activity_end_time: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_start_time: Optional[str] = None
    activity_status: Optional[str] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    voucher_template_list: Optional[List[VoucherTemplate]] = None

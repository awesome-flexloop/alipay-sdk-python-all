#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherItem import VoucherItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityVoucherInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_status: Optional[str] = None
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    voucher_list: Optional[List[VoucherItem]] = None

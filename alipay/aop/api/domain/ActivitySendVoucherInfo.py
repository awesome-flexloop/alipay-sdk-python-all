#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivitySendVoucherInfo(AlipayModel):
    activity_id: Optional[str] = None
    merchant_order_url: Optional[str] = None
    out_biz_no: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_code_url: Optional[str] = None

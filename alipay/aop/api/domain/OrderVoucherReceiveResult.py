#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderVoucherReceiveResult(AlipayModel):
    activity_id: Optional[str] = None
    error_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    result: Optional[str] = None
    retry: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_id: Optional[str] = None

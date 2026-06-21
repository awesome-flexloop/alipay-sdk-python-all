#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserVoucherBaseInfo(AlipayModel):
    associate_trade_no: Optional[str] = None
    belong_merchant_id: Optional[str] = None
    create_time: Optional[str] = None
    valid_begin_time: Optional[str] = None
    valid_end_time: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_max_use_times: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_status: Optional[str] = None
    voucher_used_times: Optional[str] = None

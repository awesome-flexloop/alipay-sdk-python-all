#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleVoucherInfo(AlipayModel):
    voucher_amount: Optional[str] = None
    voucher_expire_time: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_receive_time: Optional[str] = None
    voucher_status: Optional[str] = None

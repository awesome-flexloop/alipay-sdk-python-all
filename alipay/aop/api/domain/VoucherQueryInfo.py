#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherQueryInfo(AlipayModel):
    active_time: Optional[str] = None
    amount: Optional[str] = None
    available_amount: Optional[str] = None
    expired_time: Optional[str] = None
    send_time: Optional[str] = None
    template_id: Optional[str] = None
    used_count: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_status: Optional[str] = None
    voucher_type: Optional[str] = None

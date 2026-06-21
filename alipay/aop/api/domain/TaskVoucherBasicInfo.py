#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskVoucherBasicInfo(AlipayModel):
    logo: Optional[str] = None
    reduction_amount: Optional[str] = None
    threshold_amount: Optional[str] = None
    total_used_count: Optional[str] = None
    used_count: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_template_no: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVunueOrdervoucherVerifyModel(AlipayModel):
    desc: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_voucher_id: Optional[str] = None
    verify_count: Optional[str] = None
    verify_status: Optional[str] = None

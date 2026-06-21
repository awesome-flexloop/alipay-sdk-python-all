#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardVoucherBenefitInfo(AlipayModel):
    modulus: Optional[str] = None
    voucher_activity_id: Optional[str] = None
    voucher_type: Optional[str] = None
    vouvher_type: Optional[str] = None

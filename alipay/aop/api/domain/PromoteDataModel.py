#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoteDataModel(AlipayModel):
    checked_voucher_num: Optional[str] = None
    claim_voucher_num: Optional[str] = None
    commission_amount: Optional[str] = None

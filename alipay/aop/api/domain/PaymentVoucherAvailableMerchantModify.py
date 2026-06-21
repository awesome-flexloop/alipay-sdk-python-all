#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentVoucherAvailableMerchantModify(AlipayModel):
    available_pids: Optional[str] = None
    available_smids: Optional[str] = None

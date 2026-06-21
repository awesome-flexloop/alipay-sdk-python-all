#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentRefundItemDTO(AlipayModel):
    installment_no: Optional[str] = None
    refund_amount: Optional[str] = None
    type: Optional[str] = None

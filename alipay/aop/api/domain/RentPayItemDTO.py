#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayItemDTO(AlipayModel):
    amount: Optional[str] = None
    installment_no: Optional[str] = None
    pay_amount: Optional[str] = None
    reduction: Optional[str] = None
    type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountWf import AmountWf
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillDetailResult(AlipayModel):
    balanceamt: Optional[AmountWf] = None
    billno: Optional[str] = None
    duedate: Optional[str] = None
    encashamt: Optional[AmountWf] = None
    startdate: Optional[str] = None
    status: Optional[str] = None

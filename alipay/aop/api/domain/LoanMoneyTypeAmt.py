#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LoanMoneyTypeAmt(AlipayModel):
    fee: Optional[str] = None
    intr: Optional[str] = None
    ovd_fine: Optional[str] = None
    ovd_int: Optional[str] = None
    ovd_int_pny: Optional[str] = None
    ovd_prin: Optional[str] = None
    ovd_prin_pny: Optional[str] = None
    prin: Optional[str] = None

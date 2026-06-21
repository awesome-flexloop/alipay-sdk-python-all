#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCreditAutofinanceLoanPlanQueryModel(AlipayModel):
    extparam: Optional[str] = None
    orgcode: Optional[str] = None
    productcode: Optional[str] = None
    seqno: Optional[str] = None
    uid: Optional[str] = None

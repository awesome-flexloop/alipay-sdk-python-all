#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCreditAutofinanceLoanCloseModel(AlipayModel):
    applyno: Optional[str] = None
    orgcode: Optional[str] = None
    outorderno: Optional[str] = None
    reson: Optional[str] = None
    type: Optional[str] = None

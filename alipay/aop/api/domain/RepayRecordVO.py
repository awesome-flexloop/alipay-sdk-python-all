#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountWf import AmountWf
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepayRecordVO(AlipayModel):
    accountextno: Optional[str] = None
    repayamt: Optional[AmountWf] = None
    repaydate: Optional[str] = None
    repaytype: Optional[str] = None

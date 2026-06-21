#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountWf import AmountWf
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class McaStoreLoanableDetail(AlipayModel):
    admit: Optional[str] = None
    loanableamt: Optional[AmountWf] = None
    sellerid: Optional[str] = None

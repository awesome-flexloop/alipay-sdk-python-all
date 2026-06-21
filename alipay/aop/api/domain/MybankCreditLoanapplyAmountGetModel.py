#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyAmountGetModel(AlipayModel):
    biztype: Optional[str] = None
    enddate: Optional[str] = None
    extinfo: Optional[str] = None
    gainamount: Optional[str] = None
    operatesource: Optional[str] = None
    requestid: Optional[str] = None
    scene: Optional[str] = None
    site: Optional[str] = None
    siteuserid: Optional[str] = None
    startdate: Optional[str] = None
    subbiztype: Optional[str] = None

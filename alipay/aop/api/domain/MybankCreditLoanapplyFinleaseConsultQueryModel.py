#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyFinleaseConsultQueryModel(AlipayModel):
    corporationname: Optional[str] = None
    open_id: Optional[str] = None
    registrationno: Optional[str] = None
    userid: Optional[str] = None

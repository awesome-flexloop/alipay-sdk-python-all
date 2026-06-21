#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditRateNoAuth import CreditRateNoAuth
from alipay.aop.api.domain.CreditRatePartialAuth import CreditRatePartialAuth
from alipay.aop.api.domain.Dowsure import Dowsure
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateExtInfo(AlipayModel):
    cr_no_auth: Optional[CreditRateNoAuth] = None
    cr_partial_auth: Optional[CreditRatePartialAuth] = None
    dowsure: Optional[Dowsure] = None

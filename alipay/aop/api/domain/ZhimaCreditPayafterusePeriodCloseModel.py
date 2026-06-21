#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPayafterusePeriodCloseModel(AlipayModel):
    auth_id: Optional[str] = None
    out_period_no: Optional[str] = None

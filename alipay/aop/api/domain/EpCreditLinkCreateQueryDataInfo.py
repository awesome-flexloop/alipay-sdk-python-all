#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditRateResult import CreditRateResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCreditLinkCreateQueryDataInfo(AlipayModel):
    cr_result: Optional[CreditRateResult] = None

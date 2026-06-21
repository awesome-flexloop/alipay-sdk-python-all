#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsurancePeriod import InsurancePeriod
from alipay.aop.api.domain.RecomProduct import RecomProduct
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskHahaIsptestQueryModel(AlipayModel):
    test_five: Optional[InsurancePeriod] = None
    test_four: Optional[RecomProduct] = None
    test_one: Optional[str] = None
    test_three: Optional[str] = None
    test_two: Optional[str] = None

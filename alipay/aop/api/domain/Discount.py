#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Benefit import Benefit
from alipay.aop.api.domain.BenefitAmount import BenefitAmount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Discount(AlipayModel):
    benefit_amounts: Optional[List[BenefitAmount]] = None
    benefit_desc: Optional[str] = None
    benefit_money: Optional[str] = None
    benefit_service: Optional[List[Benefit]] = None
    cost: Optional[str] = None
    name: Optional[str] = None
    rule_desc: Optional[str] = None
    type: Optional[str] = None

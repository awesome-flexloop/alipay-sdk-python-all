#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitGradePoint import BenefitGradePoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserInfoAndBenefitQueryResult(AlipayModel):
    balance: Optional[str] = None
    benefit_info_list: Optional[List[BenefitGradePoint]] = None
    grade: Optional[str] = None

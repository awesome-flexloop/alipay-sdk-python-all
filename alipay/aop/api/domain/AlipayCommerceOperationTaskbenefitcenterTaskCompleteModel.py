#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitInfoDTO import BenefitInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTaskbenefitcenterTaskCompleteModel(AlipayModel):
    benefit_list: Optional[List[BenefitInfoDTO]] = None
    task_code: Optional[str] = None
    task_template_code: Optional[str] = None
    user_unique_code: Optional[str] = None

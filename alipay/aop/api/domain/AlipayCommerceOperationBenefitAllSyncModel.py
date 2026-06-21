#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityBenefit import ActivityBenefit
from alipay.aop.api.domain.PrivilegeBenefit import PrivilegeBenefit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBenefitAllSyncModel(AlipayModel):
    activity_benefit_list: Optional[List[ActivityBenefit]] = None
    privilege_benefit_list: Optional[List[PrivilegeBenefit]] = None
    template_id: Optional[str] = None

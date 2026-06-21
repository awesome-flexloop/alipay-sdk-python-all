#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityBenefit import ActivityBenefit
from alipay.aop.api.domain.PrivilegeBenefit import PrivilegeBenefit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBenefitSingleSyncModel(AlipayModel):
    action: Optional[str] = None
    activity_benefit: Optional[ActivityBenefit] = None
    privilege_benefit: Optional[PrivilegeBenefit] = None
    template_id: Optional[str] = None

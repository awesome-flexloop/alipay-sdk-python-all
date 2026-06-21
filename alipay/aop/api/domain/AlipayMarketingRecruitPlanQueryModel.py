#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitEnrollMerchant import RecruitEnrollMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingRecruitPlanQueryModel(AlipayModel):
    enroll_merchant: Optional[RecruitEnrollMerchant] = None
    plan_id: Optional[str] = None

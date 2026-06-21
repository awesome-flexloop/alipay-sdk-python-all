#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecruitEnrollMerchant import RecruitEnrollMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingRecruitPlanlistQueryModel(AlipayModel):
    enroll_merchant: Optional[RecruitEnrollMerchant] = None
    enroll_scene_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None

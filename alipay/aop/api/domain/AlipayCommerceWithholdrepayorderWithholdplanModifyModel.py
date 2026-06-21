#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndustryWithholdPlanDTO import IndustryWithholdPlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdrepayorderWithholdplanModifyModel(AlipayModel):
    agreement_no: Optional[str] = None
    external_agreement_no: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    repay_plan: Optional[List[IndustryWithholdPlanDTO]] = None
    sign_scene: Optional[str] = None
    stage: Optional[str] = None
    user_id: Optional[str] = None

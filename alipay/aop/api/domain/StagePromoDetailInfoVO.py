#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstallmentPlanPromoDetailInfoVO import InstallmentPlanPromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StagePromoDetailInfoVO(AlipayModel):
    installment_plan_promo_detail_info_list: Optional[List[InstallmentPlanPromoDetailInfoVO]] = None
    stage_no: Optional[str] = None

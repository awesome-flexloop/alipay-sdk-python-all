#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentInstallmentPlanPromoDetailInfoVO import RentInstallmentPlanPromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentStagePromoDetailInfoVO(AlipayModel):
    installment_plan_promo_detail_info_list: Optional[List[RentInstallmentPlanPromoDetailInfoVO]] = None
    stage_no: Optional[str] = None

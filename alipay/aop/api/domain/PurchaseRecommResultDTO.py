#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsAgreementDTO import InsAgreementDTO
from alipay.aop.api.domain.PurchaseInsurePlanDTO import PurchaseInsurePlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseRecommResultDTO(AlipayModel):
    agreement_list: Optional[List[InsAgreementDTO]] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    insure_plans: Optional[List[PurchaseInsurePlanDTO]] = None
    product_code: Optional[str] = None
    product_desc: Optional[str] = None
    product_info_url: Optional[str] = None
    product_plan_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    show_uninsured_option: Optional[str] = None

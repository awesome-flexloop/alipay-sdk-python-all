#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsAgreementDTO import InsAgreementDTO
from alipay.aop.api.domain.InsurePlanDTO import InsurePlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureRecommResultDTO(AlipayModel):
    agreement_list: Optional[List[InsAgreementDTO]] = None
    inst_id: Optional[str] = None
    inst_logo: Optional[str] = None
    inst_name: Optional[str] = None
    inst_short_name: Optional[str] = None
    insure_plans: Optional[List[InsurePlanDTO]] = None
    premium_payer_type: Optional[str] = None
    prod_no: Optional[str] = None
    product_code: Optional[str] = None
    product_desc: Optional[str] = None
    product_info_url: Optional[str] = None
    product_name: Optional[str] = None
    product_plan_id: Optional[str] = None
    recommend_flow_id: Optional[str] = None
    show_uninsured_option: Optional[str] = None
    sp_no: Optional[str] = None

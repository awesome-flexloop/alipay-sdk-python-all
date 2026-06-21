#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsAgreementDTO import InsAgreementDTO
from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.domain.PurchaseInsurePlanDTO import PurchaseInsurePlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PurchaseQueryResultDTO(AlipayModel):
    agreement_list: Optional[List[InsAgreementDTO]] = None
    effect_time: Optional[str] = None
    end_time: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    insure_plans: Optional[List[PurchaseInsurePlanDTO]] = None
    issued_amount: Optional[str] = None
    partner_org_id: Optional[str] = None
    product_code: Optional[str] = None
    product_desc: Optional[str] = None
    product_info_url: Optional[str] = None
    product_name: Optional[str] = None
    product_plan_id: Optional[str] = None
    purchase_contract_id: Optional[str] = None
    related_subject_id: Optional[str] = None
    related_subject_type: Optional[str] = None
    renew: Optional[str] = None
    renew_period: Optional[InsPeriodDTO] = None
    show_uninsured_option: Optional[str] = None
    status: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None

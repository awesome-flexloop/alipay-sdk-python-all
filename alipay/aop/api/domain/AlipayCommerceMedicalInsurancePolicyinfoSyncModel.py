#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContinuousPlan import ContinuousPlan
from alipay.aop.api.domain.Coverage import Coverage
from alipay.aop.api.domain.RelatedPerson import RelatedPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsurancePolicyinfoSyncModel(AlipayModel):
    company_type: Optional[str] = None
    continuous_frequency: Optional[str] = None
    continuous_period: Optional[str] = None
    continuous_plan_list: Optional[List[ContinuousPlan]] = None
    coverage_list: Optional[List[Coverage]] = None
    currency: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    electronic_policy_url: Optional[str] = None
    ext_info: Optional[str] = None
    first_premium: Optional[str] = None
    insured_time: Optional[str] = None
    issue_time: Optional[str] = None
    old_policy_no: Optional[str] = None
    open_id: Optional[str] = None
    pay_time: Optional[str] = None
    pay_trade_no: Optional[str] = None
    person_list: Optional[List[RelatedPerson]] = None
    policy_entity_type: Optional[str] = None
    policy_no: Optional[str] = None
    policy_type: Optional[str] = None
    premium: Optional[str] = None
    prod_name: Optional[str] = None
    prod_no: Optional[str] = None
    product_scheme_code: Optional[str] = None
    source_policy_no: Optional[str] = None
    status: Optional[str] = None
    sum_insured: Optional[str] = None
    surrender_amount: Optional[str] = None
    surrender_reason: Optional[str] = None
    surrender_time: Optional[str] = None
    suspended_reason: Optional[str] = None
    suspended_time: Optional[str] = None
    total_premium: Optional[str] = None
    user_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DynamicRentBillingRuleDTO import DynamicRentBillingRuleDTO
from alipay.aop.api.domain.FixedRentBillingRuleDTO import FixedRentBillingRuleDTO
from alipay.aop.api.domain.PeriodPayBillingRuleDTO import PeriodPayBillingRuleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolcreditserviceprodProductCreateormodifyModel(AlipayModel):
    credit_service_type: Optional[str] = None
    deposit_amount: Optional[str] = None
    description: Optional[str] = None
    dynamic_rent_billing_rule: Optional[DynamicRentBillingRuleDTO] = None
    fixed_rent_billing_rule: Optional[FixedRentBillingRuleDTO] = None
    out_product_no: Optional[str] = None
    period_pay_billing_rule: Optional[PeriodPayBillingRuleDTO] = None
    post_payment_name: Optional[str] = None
    product_cover_pic_url: Optional[str] = None
    product_name: Optional[str] = None
    product_no: Optional[str] = None
    purchase_note: Optional[str] = None
    scene_category_code: Optional[str] = None
    smid: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommercialInsuranceParams import CommercialInsuranceParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPaymentPreconsultModel(AlipayModel):
    amount: Optional[str] = None
    business_scene: Optional[str] = None
    callback_url: Optional[str] = None
    commercial_insurance_params: Optional[CommercialInsuranceParams] = None
    drug_store_tag: Optional[str] = None
    payment_city_code: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_cert_type: Optional[str] = None
    user_mobile_no: Optional[str] = None
    user_name: Optional[str] = None

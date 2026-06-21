#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignMerchantParams import SignMerchantParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementSignParams(AlipayModel):
    buckle_app_id: Optional[str] = None
    buckle_merchant_id: Optional[str] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    personal_product_code: Optional[str] = None
    promo_params: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_validity_period: Optional[str] = None
    sub_merchant: Optional[SignMerchantParams] = None
    third_party_type: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.domain.DeviceParams import DeviceParams
from alipay.aop.api.domain.IdentityParams import IdentityParams
from alipay.aop.api.domain.PeriodRuleParams import PeriodRuleParams
from alipay.aop.api.domain.ProdParams import ProdParams
from alipay.aop.api.domain.SpecifiedAsset import SpecifiedAsset
from alipay.aop.api.domain.SpecifiedChannelParam import SpecifiedChannelParam
from alipay.aop.api.domain.SpecifiedDeductRuleParams import SpecifiedDeductRuleParams
from alipay.aop.api.domain.SubMerchantParams import SubMerchantParams
from alipay.aop.api.domain.ZmAuthParams import ZmAuthParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementPageSignModel(AlipayModel):
    access_params: Optional[AccessParams] = None
    agreement_effect_type: Optional[str] = None
    allow_huazhi_degrade: Optional[str] = None
    device_params: Optional[DeviceParams] = None
    effect_time: Optional[str] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    identity_params: Optional[IdentityParams] = None
    merchant_process_url: Optional[str] = None
    out_risk_info: Optional[str] = None
    pass_params: Optional[str] = None
    period_rule_params: Optional[PeriodRuleParams] = None
    personal_product_code: Optional[str] = None
    prod_params: Optional[ProdParams] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_validity_period: Optional[str] = None
    specified_asset: Optional[SpecifiedAsset] = None
    specified_deduct_rule_params: Optional[SpecifiedDeductRuleParams] = None
    specified_sort_channel_params: Optional[SpecifiedChannelParam] = None
    sub_merchant: Optional[SubMerchantParams] = None
    third_party_type: Optional[str] = None
    user_age_range: Optional[str] = None
    zm_auth_params: Optional[ZmAuthParams] = None

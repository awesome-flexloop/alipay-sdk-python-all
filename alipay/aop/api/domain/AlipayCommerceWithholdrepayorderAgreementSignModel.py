#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.domain.DeviceParam import DeviceParam
from alipay.aop.api.domain.IdentityParamDetails import IdentityParamDetails
from alipay.aop.api.domain.OpenApiWithholdPlanDetailPojo import OpenApiWithholdPlanDetailPojo
from alipay.aop.api.domain.PeriodRuleParam import PeriodRuleParam
from alipay.aop.api.domain.ProdParams import ProdParams
from alipay.aop.api.domain.SpecifiedAssets import SpecifiedAssets
from alipay.aop.api.domain.SpecifiedChannelParams import SpecifiedChannelParams
from alipay.aop.api.domain.SubMerchantParam import SubMerchantParam
from alipay.aop.api.domain.ZmAuthParams import ZmAuthParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdrepayorderAgreementSignModel(AlipayModel):
    access_params: Optional[AccessParams] = None
    agreement_effect_type: Optional[str] = None
    allow_huazhi_degrade: Optional[str] = None
    device_params: Optional[DeviceParam] = None
    effect_time: Optional[str] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    identity_params: Optional[IdentityParamDetails] = None
    merchant_process_url: Optional[str] = None
    open_id: Optional[str] = None
    pass_params: Optional[str] = None
    period_count: Optional[str] = None
    period_rule_params: Optional[PeriodRuleParam] = None
    personal_product_code: Optional[str] = None
    plan_detail: Optional[List[OpenApiWithholdPlanDetailPojo]] = None
    prod_params: Optional[ProdParams] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_validity_period: Optional[str] = None
    specified_asset: Optional[SpecifiedAssets] = None
    specified_sort_channel_params: Optional[SpecifiedChannelParams] = None
    sub_merchant: Optional[SubMerchantParam] = None
    third_party_type: Optional[str] = None
    total_repay_amount: Optional[str] = None
    user_age_range: Optional[str] = None
    user_id: Optional[str] = None
    zm_auth_params: Optional[ZmAuthParams] = None

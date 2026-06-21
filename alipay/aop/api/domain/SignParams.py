#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.domain.OpenApiSpecifiedChannelParamsPojo import OpenApiSpecifiedChannelParamsPojo
from alipay.aop.api.domain.PeriodRuleParams import PeriodRuleParams
from alipay.aop.api.domain.SignMerchantParams import SignMerchantParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignParams(AlipayModel):
    access_params: Optional[AccessParams] = None
    allow_huazhi_degrade: Optional[str] = None
    effect_time: Optional[str] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    period_rule_params: Optional[PeriodRuleParams] = None
    personal_product_code: Optional[str] = None
    product_code: Optional[str] = None
    recommend_sort_channel_params: Optional[List[OpenApiSpecifiedChannelParamsPojo]] = None
    sign_notify_url: Optional[str] = None
    sign_scene: Optional[str] = None
    sub_merchant: Optional[SignMerchantParams] = None

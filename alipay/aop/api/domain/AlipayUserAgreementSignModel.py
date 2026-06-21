#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetParams import AssetParams
from alipay.aop.api.domain.DeviceParams import DeviceParams
from alipay.aop.api.domain.PeriodRuleParams import PeriodRuleParams
from alipay.aop.api.domain.ProdParams import ProdParams
from alipay.aop.api.domain.SpecifiedChannelParam import SpecifiedChannelParam
from alipay.aop.api.domain.VerifyParams import VerifyParams
from alipay.aop.api.domain.ZmAuthParams import ZmAuthParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementSignModel(AlipayModel):
    alipay_logon_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    asset_params: Optional[AssetParams] = None
    binded_mobile: Optional[str] = None
    confirm_type: Optional[str] = None
    device_params: Optional[DeviceParams] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    pass_params: Optional[str] = None
    period_rule_params: Optional[PeriodRuleParams] = None
    personal_product_code: Optional[str] = None
    prod_params: Optional[ProdParams] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    provisioning_bundle_id: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_validity_period: Optional[str] = None
    specified_channel: Optional[List[SpecifiedChannelParam]] = None
    sub_merchant: Optional[str] = None
    third_party_type: Optional[str] = None
    user_age_range: Optional[str] = None
    verify_params: Optional[VerifyParams] = None
    zm_auth_params: Optional[ZmAuthParams] = None

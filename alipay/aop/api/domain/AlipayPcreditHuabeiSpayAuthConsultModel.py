#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtInfos import ExtInfos
from alipay.aop.api.domain.MerchantIDInfo import MerchantIDInfo
from alipay.aop.api.domain.UserDInfo import UserDInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSpayAuthConsultModel(AlipayModel):
    asset_type_code: Optional[str] = None
    biz_type: Optional[str] = None
    business_code: Optional[str] = None
    ext_infos: Optional[ExtInfos] = None
    fee_rate_percent: Optional[str] = None
    fee_taker_role: Optional[str] = None
    link_mode: Optional[str] = None
    merchant: Optional[MerchantIDInfo] = None
    payment_mode: Optional[str] = None
    receive_mode: Optional[str] = None
    total_install_num: Optional[str] = None
    total_payment_amount: Optional[str] = None
    user: Optional[UserDInfo] = None
    user_id: Optional[str] = None

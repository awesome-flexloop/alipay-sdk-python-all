#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthInfo import AuthInfo
from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransPayModel(AlipayModel):
    auth_info: Optional[AuthInfo] = None
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    passback_params: Optional[str] = None
    payee_info: Optional[Participant] = None
    payer_info: Optional[Participant] = None
    product_code: Optional[str] = None
    refund_time_expire: Optional[str] = None
    remark: Optional[str] = None
    time_expire: Optional[str] = None
    trans_amount: Optional[str] = None

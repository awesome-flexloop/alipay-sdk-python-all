#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FQExtendParams import FQExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSharecodeHbfqCreateModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_link: Optional[str] = None
    biz_scene: Optional[str] = None
    ext_info: Optional[FQExtendParams] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    seller_id: Optional[str] = None
    source: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    time_out: Optional[str] = None

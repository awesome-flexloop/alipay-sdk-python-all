#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.domain.PayerPaymentDTO import PayerPaymentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransInnovateAppCreateandpayModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[Participant] = None
    payer_enable_channels_info_list: Optional[List[PayerPaymentDTO]] = None
    payer_info: Optional[Participant] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    time_expire: Optional[str] = None
    trans_amount: Optional[str] = None

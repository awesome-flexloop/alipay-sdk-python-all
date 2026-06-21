#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrISVPaymentInfoDTO import IndrISVPaymentInfoDTO
from alipay.aop.api.domain.IndrISVUserDTO import IndrISVUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndrpreorderCreateModel(AlipayModel):
    alipay_login_id: Optional[str] = None
    buyer_info: Optional[IndrISVUserDTO] = None
    payer_info: Optional[IndrISVUserDTO] = None
    payment_info: Optional[IndrISVPaymentInfoDTO] = None
    pre_order_id: Optional[str] = None
    request_id: Optional[str] = None
    scene_custom_param: Optional[str] = None
    scene_type: Optional[str] = None

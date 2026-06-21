#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.domain.TransOrderDetail import TransOrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransMergePrecreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_title: Optional[str] = None
    payer_info: Optional[Participant] = None
    product_code: Optional[str] = None
    time_expire: Optional[str] = None
    trans_order_list: Optional[List[TransOrderDetail]] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceFeeExtInfo(AlipayModel):
    city_name: Optional[str] = None
    origin_consume_amount: Optional[str] = None
    origin_peer_pay_amount: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None

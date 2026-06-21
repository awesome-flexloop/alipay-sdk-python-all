#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderDetailInfo import OrderDetailInfo
from alipay.aop.api.domain.OutPromoInfo import OutPromoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPromodecisionOrderconsultQueryModel(AlipayModel):
    open_id: Optional[str] = None
    order_detail_info: Optional[OrderDetailInfo] = None
    out_promo_info: Optional[OutPromoInfo] = None
    user_id: Optional[str] = None

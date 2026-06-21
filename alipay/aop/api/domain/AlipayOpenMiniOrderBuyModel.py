#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderBuyDTO import OrderBuyDTO
from alipay.aop.api.domain.PromoDetailInfoDTO import PromoDetailInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderBuyModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_logon_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    mini_order_create_requests: Optional[List[OrderBuyDTO]] = None
    order_buy_no: Optional[str] = None
    promo_detail_info: Optional[PromoDetailInfoDTO] = None
    source_id: Optional[str] = None
    timeout_express: Optional[str] = None

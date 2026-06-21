#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SendOrderContactInfoDTO import SendOrderContactInfoDTO
from alipay.aop.api.domain.ShopInfoDTO import ShopInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleLogisticsInfoDTO(AlipayModel):
    delivery_id: Optional[str] = None
    pick_up_code: Optional[str] = None
    send_order_contact_info: Optional[SendOrderContactInfoDTO] = None
    shop_info: Optional[ShopInfoDTO] = None
    waybill_id: Optional[str] = None

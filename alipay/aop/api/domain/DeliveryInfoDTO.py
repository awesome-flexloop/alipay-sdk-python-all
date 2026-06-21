#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsItemDTO import GoodsItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryInfoDTO(AlipayModel):
    delivery_id: Optional[str] = None
    item_info_list: Optional[List[GoodsItemDTO]] = None
    period: Optional[str] = None
    send_division_code: Optional[str] = None
    waybill_id: Optional[str] = None

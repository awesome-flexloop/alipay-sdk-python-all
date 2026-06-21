#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniGoodsDetailInfoDTO import MiniGoodsDetailInfoDTO
from alipay.aop.api.domain.PayInfoDTO import PayInfoDTO
from alipay.aop.api.domain.PriceInfoDTO import PriceInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniOrderDetailDTO(AlipayModel):
    item_infos: Optional[List[MiniGoodsDetailInfoDTO]] = None
    pay_info: Optional[PayInfoDTO] = None
    price_info: Optional[PriceInfoDTO] = None

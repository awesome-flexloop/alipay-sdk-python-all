#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.domain.GroupBuyInfo import GroupBuyInfo
from alipay.aop.api.domain.OrderItemInfoVO import OrderItemInfoVO
from alipay.aop.api.domain.OrderTagInfo import OrderTagInfo
from alipay.aop.api.domain.PayInfoVO import PayInfoVO
from alipay.aop.api.domain.PriceInfoVO import PriceInfoVO
from alipay.aop.api.domain.PromoApplyInfoVO import PromoApplyInfoVO
from alipay.aop.api.domain.PromoInfoVO import PromoInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDetailInfoVO(AlipayModel):
    business_order_tag_info_list: Optional[List[AttrExtInfoDTO]] = None
    group_buy_info: Optional[GroupBuyInfo] = None
    item_infos: Optional[List[OrderItemInfoVO]] = None
    order_tag_info: Optional[OrderTagInfo] = None
    pay_info: Optional[PayInfoVO] = None
    price_info: Optional[PriceInfoVO] = None
    promo_apply_info: Optional[PromoApplyInfoVO] = None
    promo_info: Optional[PromoInfoVO] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayItemDescription import AlipayItemDescription
from alipay.aop.api.domain.AlipayItemGoodsList import AlipayItemGoodsList
from alipay.aop.api.domain.AlipayItemLimitPeriodInfo import AlipayItemLimitPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayItemVoucherTemplete(AlipayModel):
    delay_minute: Optional[str] = None
    desc_details: Optional[List[AlipayItemDescription]] = None
    discount_rate: Optional[str] = None
    external_goods_list: Optional[AlipayItemGoodsList] = None
    limit_period_info_list: Optional[List[AlipayItemLimitPeriodInfo]] = None
    original_amount: Optional[str] = None
    original_rate: Optional[str] = None
    reduce_to_amount: Optional[str] = None
    rounding_rule: Optional[str] = None
    threshold_amount: Optional[str] = None
    threshold_quantity: Optional[str] = None
    valid_period: Optional[str] = None
    value_amount: Optional[str] = None
    voucher_desc: Optional[str] = None
    voucher_type: Optional[str] = None

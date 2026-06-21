#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayDataItemDescription import AlipayDataItemDescription
from alipay.aop.api.domain.AlipayDataItemGoodsList import AlipayDataItemGoodsList
from alipay.aop.api.domain.AlipayDataItemLimitPeriodInfo import AlipayDataItemLimitPeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataItemVoucherTemplete(AlipayModel):
    delay_minute: Optional[str] = None
    desc_details: Optional[List[AlipayDataItemDescription]] = None
    discount_rate: Optional[str] = None
    external_goods_list: Optional[AlipayDataItemGoodsList] = None
    limit_period_info_list: Optional[AlipayDataItemLimitPeriodInfo] = None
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

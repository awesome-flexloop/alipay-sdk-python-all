#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemThirdPartyInfo import ItemThirdPartyInfo
from alipay.aop.api.domain.OrderTimestampInfo import OrderTimestampInfo
from alipay.aop.api.domain.ReverseOrderInfo import ReverseOrderInfo
from alipay.aop.api.domain.ShopThirdPartyInfo import ShopThirdPartyInfo
from alipay.aop.api.domain.ThirdPartyExtInfo import ThirdPartyExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrderSyncModel(AlipayModel):
    alipay_order_no: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_id_type: Optional[str] = None
    channel_order_no: Optional[str] = None
    channel_type: Optional[str] = None
    delivery_fee: Optional[str] = None
    ext_info: Optional[List[ThirdPartyExtInfo]] = None
    item_list: Optional[List[ItemThirdPartyInfo]] = None
    medical_insurance_amount: Optional[str] = None
    order_scene: Optional[str] = None
    order_status: Optional[str] = None
    order_time_info: Optional[OrderTimestampInfo] = None
    packing_fee: Optional[str] = None
    pay_amount: Optional[str] = None
    reverse_order_list: Optional[List[ReverseOrderInfo]] = None
    self_pay_amount: Optional[str] = None
    shop_info: Optional[ShopThirdPartyInfo] = None
    total_amount: Optional[str] = None
    trade_type: Optional[str] = None

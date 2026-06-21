#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExt import OrderExt
from alipay.aop.api.domain.StoreOrderGood import StoreOrderGood
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantOrderStoreCreateModel(AlipayModel):
    buyer_id: Optional[str] = None
    contact_phone: Optional[str] = None
    ext: Optional[List[OrderExt]] = None
    goods_info_list: Optional[List[StoreOrderGood]] = None
    invalid_time: Optional[str] = None
    memo: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    seller_id: Optional[str] = None
    shop_id: Optional[str] = None
    store_open_id: Optional[str] = None
    user_name: Optional[str] = None

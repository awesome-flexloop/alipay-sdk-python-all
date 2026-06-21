#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcOrderExtInfo import EcOrderExtInfo
from alipay.aop.api.domain.EcOrderGoodsInfo import EcOrderGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    discount_amount: Optional[str] = None
    ext_info: Optional[List[EcOrderExtInfo]] = None
    goods_info: Optional[List[EcOrderGoodsInfo]] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[str] = None
    source_app: Optional[str] = None
    trade_no: Optional[str] = None

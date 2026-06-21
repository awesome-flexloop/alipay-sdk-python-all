#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtensionMap import ExtensionMap
from alipay.aop.api.domain.GasDiscountInfo import GasDiscountInfo
from alipay.aop.api.domain.GoodsInfoDetail import GoodsInfoDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceGasOrderSyncModel(AlipayModel):
    create_time: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_list: Optional[List[GasDiscountInfo]] = None
    ext_info: Optional[ExtensionMap] = None
    goods_info: Optional[List[GoodsInfoDetail]] = None
    inst_code: Optional[str] = None
    inst_pid: Optional[str] = None
    modified_time: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[str] = None
    payment_time: Optional[str] = None
    source_channel: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
    user_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessParams import BusinessParams
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOrderPrepayModel(AlipayModel):
    body: Optional[str] = None
    business_params: Optional[BusinessParams] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    merchant_return_url: Optional[str] = None
    order_scene: Optional[str] = None
    out_trade_no: Optional[str] = None
    payment_inst: Optional[str] = None
    payment_type: Optional[str] = None
    product_code: Optional[str] = None
    royalty_info: Optional[RoyaltyInfo] = None
    seller_id: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    subject: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None

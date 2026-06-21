#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BankGoodsDetail import BankGoodsDetail
from alipay.aop.api.domain.OrderExtendParams import OrderExtendParams
from alipay.aop.api.domain.UserInfoDetail import UserInfoDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeBusinessOrderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    buyer_info: Optional[UserInfoDetail] = None
    currency_value: Optional[str] = None
    goods_detail: Optional[List[BankGoodsDetail]] = None
    match_account_no: Optional[str] = None
    order_extend_params: Optional[OrderExtendParams] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    request_no: Optional[str] = None
    seller_info: Optional[UserInfoDetail] = None
    timeout_express: Optional[str] = None

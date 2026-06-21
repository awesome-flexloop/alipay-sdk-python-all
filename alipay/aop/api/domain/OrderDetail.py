#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessParams import BusinessParams
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.PromoParam import PromoParam
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDetail(AlipayModel):
    app_id: Optional[str] = None
    body: Optional[str] = None
    business_params: Optional[BusinessParams] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    promo_params: Optional[PromoParam] = None
    royalty_info: Optional[RoyaltyInfo] = None
    seller_id: Optional[str] = None
    seller_logon_id: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    show_url: Optional[str] = None
    sub_merchant: Optional[SubMerchant] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None

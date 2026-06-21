#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtUserInfo import ExtUserInfo
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.InvoiceInfo import InvoiceInfo
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.domain.SignParams import SignParams
from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeAppPayModel(AlipayModel):
    agreement_sign_params: Optional[SignParams] = None
    body: Optional[str] = None
    business_params: Optional[str] = None
    disable_pay_channels: Optional[str] = None
    enable_pay_channels: Optional[str] = None
    ext_user_info: Optional[ExtUserInfo] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    goods_type: Optional[str] = None
    invoice_info: Optional[InvoiceInfo] = None
    merchant_order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    query_options: Optional[str] = None
    royalty_info: Optional[RoyaltyInfo] = None
    seller_id: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    specified_channel: Optional[str] = None
    store_id: Optional[str] = None
    sub_merchant: Optional[SubMerchant] = None
    subject: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None

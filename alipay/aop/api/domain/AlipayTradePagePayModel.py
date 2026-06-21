#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementSignParams import AgreementSignParams
from alipay.aop.api.domain.ExtUserInfo import ExtUserInfo
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.InvoiceInfo import InvoiceInfo
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePagePayModel(AlipayModel):
    agreement_sign_params: Optional[AgreementSignParams] = None
    body: Optional[str] = None
    business_params: Optional[str] = None
    disable_pay_channels: Optional[str] = None
    enable_pay_channels: Optional[str] = None
    ext_user_info: Optional[ExtUserInfo] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    goods_type: Optional[str] = None
    integration_type: Optional[str] = None
    invoice_info: Optional[InvoiceInfo] = None
    merchant_order_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    qr_pay_mode: Optional[str] = None
    qrcode_width: Optional[str] = None
    query_options: Optional[str] = None
    request_from_url: Optional[str] = None
    royalty_info: Optional[RoyaltyInfo] = None
    settle_info: Optional[SettleInfo] = None
    store_id: Optional[str] = None
    sub_merchant: Optional[SubMerchant] = None
    subject: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BkAgentReqInfo import BkAgentReqInfo
from alipay.aop.api.domain.BusinessParams import BusinessParams
from alipay.aop.api.domain.ExtUserInfo import ExtUserInfo
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.LogisticsDetail import LogisticsDetail
from alipay.aop.api.domain.ReceiverAddressInfo import ReceiverAddressInfo
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.domain.SignParams import SignParams
from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreateModel(AlipayModel):
    agreement_sign_params: Optional[SignParams] = None
    alipay_store_id: Optional[str] = None
    bkagent_req_info: Optional[BkAgentReqInfo] = None
    body: Optional[str] = None
    business_params: Optional[BusinessParams] = None
    buyer_id: Optional[str] = None
    buyer_logon_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    disable_pay_channels: Optional[str] = None
    discountable_amount: Optional[str] = None
    enable_pay_channels: Optional[str] = None
    ext_user_info: Optional[ExtUserInfo] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    logistics_detail: Optional[LogisticsDetail] = None
    merchant_order_no: Optional[str] = None
    op_app_id: Optional[str] = None
    op_buyer_open_id: Optional[str] = None
    operator_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    query_options: Optional[str] = None
    receiver_address_info: Optional[ReceiverAddressInfo] = None
    royalty_info: Optional[RoyaltyInfo] = None
    seller_id: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    store_id: Optional[str] = None
    sub_merchant: Optional[SubMerchant] = None
    subject: Optional[str] = None
    terminal_id: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None

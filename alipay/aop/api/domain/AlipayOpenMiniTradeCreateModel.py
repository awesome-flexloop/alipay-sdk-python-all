#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BkAgentReqInfoDTO import BkAgentReqInfoDTO
from alipay.aop.api.domain.BusinessParamsDTO import BusinessParamsDTO
from alipay.aop.api.domain.ExtUserInfoDTO import ExtUserInfoDTO
from alipay.aop.api.domain.ExtendParamsDTO import ExtendParamsDTO
from alipay.aop.api.domain.GoodsDetailInfoDTO import GoodsDetailInfoDTO
from alipay.aop.api.domain.LogisticsDetailDTO import LogisticsDetailDTO
from alipay.aop.api.domain.OrderExtInfoDTO import OrderExtInfoDTO
from alipay.aop.api.domain.ReceiverAddressInfoDTO import ReceiverAddressInfoDTO
from alipay.aop.api.domain.RoyaltyInfoDTO import RoyaltyInfoDTO
from alipay.aop.api.domain.SettleInfoDTO import SettleInfoDTO
from alipay.aop.api.domain.SubMerchantDTO import SubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniTradeCreateModel(AlipayModel):
    bkagent_req_info: Optional[BkAgentReqInfoDTO] = None
    body: Optional[str] = None
    business_params: Optional[BusinessParamsDTO] = None
    buyer_id: Optional[str] = None
    buyer_logon_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    discountable_amount: Optional[str] = None
    ext_info: Optional[OrderExtInfoDTO] = None
    ext_user_info: Optional[ExtUserInfoDTO] = None
    extend_params: Optional[ExtendParamsDTO] = None
    item_order_list: Optional[List[GoodsDetailInfoDTO]] = None
    logistics_info: Optional[LogisticsDetailDTO] = None
    merchant_biz_type: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    operator_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    query_options: Optional[str] = None
    receiver_address_info: Optional[ReceiverAddressInfoDTO] = None
    royalty_info: Optional[RoyaltyInfoDTO] = None
    seller_id: Optional[str] = None
    seller_open_id: Optional[str] = None
    settle_info: Optional[SettleInfoDTO] = None
    store_id: Optional[str] = None
    sub_merchant: Optional[SubMerchantDTO] = None
    subject: Optional[str] = None
    terminal_id: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemOrderInfoResult import ItemOrderInfoResult
from alipay.aop.api.domain.OrderLogisticsInformation import OrderLogisticsInformation
from alipay.aop.api.domain.OrderShopInfoResult import OrderShopInfoResult
from alipay.aop.api.domain.PreAmountInfoResult import PreAmountInfoResult
from alipay.aop.api.domain.TicketInfoResult import TicketInfoResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOrderDataOpenapiResultInfo(AlipayModel):
    amount: Optional[str] = None
    biz_no_list: Optional[str] = None
    buyer_id: Optional[str] = None
    discount_amount: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_pay: Optional[str] = None
    item_list: Optional[List[ItemOrderInfoResult]] = None
    logistics_info_list: Optional[List[OrderLogisticsInformation]] = None
    merchant_biz_type: Optional[str] = None
    merchant_order_link_page: Optional[str] = None
    merchant_order_no: Optional[str] = None
    merchant_user_id: Optional[str] = None
    open_id: Optional[str] = None
    order_detail_link_page: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    pre_cost: Optional[PreAmountInfoResult] = None
    pre_promotion: Optional[PreAmountInfoResult] = None
    real_pay_amount: Optional[str] = None
    shop_info: Optional[OrderShopInfoResult] = None
    ticket_info: Optional[TicketInfoResult] = None
    tiny_app_id: Optional[str] = None
    tiny_app_logo: Optional[str] = None
    tiny_app_name: Optional[str] = None

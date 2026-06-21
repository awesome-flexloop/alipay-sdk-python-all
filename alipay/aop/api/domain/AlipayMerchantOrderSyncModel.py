#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfoData import DiscountInfoData
from alipay.aop.api.domain.ItemOrderInfo import ItemOrderInfo
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.OrderJourneyInfo import OrderJourneyInfo
from alipay.aop.api.domain.OrderLogisticsInformationRequest import OrderLogisticsInformationRequest
from alipay.aop.api.domain.OrderShopInfo import OrderShopInfo
from alipay.aop.api.domain.TicketInfo import TicketInfo
from alipay.aop.api.domain.TicketOrderInfo import TicketOrderInfo
from alipay.aop.api.domain.UserInfomation import UserInfomation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_info: Optional[UserInfomation] = None
    buyer_open_id: Optional[str] = None
    category_id: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_info_list: Optional[List[DiscountInfoData]] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    item_order_list: Optional[List[ItemOrderInfo]] = None
    journey_order_list: Optional[List[OrderJourneyInfo]] = None
    logistics_info_list: Optional[List[OrderLogisticsInformationRequest]] = None
    order_auth_code: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_timeout_express: Optional[str] = None
    record_id: Optional[str] = None
    seller_id: Optional[str] = None
    send_msg: Optional[str] = None
    service_code: Optional[str] = None
    shop_info: Optional[OrderShopInfo] = None
    source_app: Optional[str] = None
    sync_content: Optional[str] = None
    ticket_info: Optional[TicketInfo] = None
    ticket_order_list: Optional[List[TicketOrderInfo]] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None

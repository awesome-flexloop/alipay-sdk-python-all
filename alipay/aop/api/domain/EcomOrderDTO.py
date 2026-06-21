#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomLogisticsOrderDTO import EcomLogisticsOrderDTO
from alipay.aop.api.domain.EcomSubOrderDTO import EcomSubOrderDTO
from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.domain.InsPeriodDTO import InsPeriodDTO
from alipay.aop.api.domain.InsTransportItineraryDTO import InsTransportItineraryDTO
from alipay.aop.api.domain.PayOrderDTO import PayOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomOrderDTO(AlipayModel):
    actual_pay_fee: Optional[str] = None
    attributes: Optional[str] = None
    buy_amount: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_nick: Optional[str] = None
    charge_duration: Optional[InsPeriodDTO] = None
    charge_guarantee_plan_type: Optional[str] = None
    credit_deposit_money: Optional[str] = None
    discount_fee: Optional[str] = None
    drivers: Optional[List[InsOpenUserDTO]] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    item_id: Optional[str] = None
    item_pict_url: Optional[str] = None
    item_price: Optional[str] = None
    item_title: Optional[str] = None
    item_total_value: Optional[str] = None
    itineraries: Optional[InsTransportItineraryDTO] = None
    leaser: Optional[InsOpenUserDTO] = None
    logistics_order: Optional[EcomLogisticsOrderDTO] = None
    main_order_id: Optional[str] = None
    order_end_time: Optional[str] = None
    order_fee: Optional[str] = None
    order_id: Optional[str] = None
    order_start_time: Optional[str] = None
    order_type: Optional[str] = None
    pay_order: Optional[PayOrderDTO] = None
    post_fee: Optional[str] = None
    post_type: Optional[str] = None
    seller_id: Optional[str] = None
    seller_nick: Optional[str] = None
    sub_order_list: Optional[List[EcomSubOrderDTO]] = None
    trade_days: Optional[str] = None
    trade_end_time: Optional[str] = None
    trade_pictures: Optional[str] = None
    trade_start_time: Optional[str] = None

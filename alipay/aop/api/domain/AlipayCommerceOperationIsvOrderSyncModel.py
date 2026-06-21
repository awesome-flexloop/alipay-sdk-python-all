#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CateringDeliveryInfo import CateringDeliveryInfo
from alipay.aop.api.domain.CateringGoodsInfo import CateringGoodsInfo
from alipay.aop.api.domain.CateringOrderInfo import CateringOrderInfo
from alipay.aop.api.domain.CateringServiceInfo import CateringServiceInfo
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.domain.PickUpInfo import PickUpInfo
from alipay.aop.api.domain.QueueInfo import QueueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationIsvOrderSyncModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    catering_order_info: Optional[CateringOrderInfo] = None
    delivery_info: Optional[CateringDeliveryInfo] = None
    discount_amount: Optional[str] = None
    estimate_end_time: Optional[str] = None
    estimate_start_time: Optional[str] = None
    goods_info: Optional[CateringGoodsInfo] = None
    goods_queue_num: Optional[str] = None
    invoice_url: Optional[str] = None
    low_carbon_behavior: Optional[str] = None
    merchant_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_extra_info: Optional[List[ExtraInfo]] = None
    order_modify_time: Optional[str] = None
    order_queue_num: Optional[str] = None
    order_source: Optional[str] = None
    order_type: Optional[str] = None
    payment_amount: Optional[str] = None
    pick_up_info: Optional[PickUpInfo] = None
    queue_info: Optional[QueueInfo] = None
    rebate_pid: Optional[str] = None
    record_id: Optional[str] = None
    reorder_url: Optional[str] = None
    service_code: Optional[str] = None
    service_info: Optional[CateringServiceInfo] = None
    status: Optional[str] = None
    trade_no: Optional[str] = None

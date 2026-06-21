#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarRentalGoodsInfo import CarRentalGoodsInfo
from alipay.aop.api.domain.CarRentalInfo import CarRentalInfo
from alipay.aop.api.domain.CarRentalVehicleInfo import CarRentalVehicleInfo
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarrentalOrderSyncModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    car_rental_info: Optional[CarRentalInfo] = None
    discount_amount: Optional[str] = None
    goods_info: Optional[CarRentalGoodsInfo] = None
    merchant_order_no: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_extra_info: Optional[List[ExtraInfo]] = None
    order_modify_time: Optional[str] = None
    order_source: Optional[str] = None
    order_type: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_type: Optional[str] = None
    record_id: Optional[str] = None
    service_code: Optional[str] = None
    status: Optional[str] = None
    sub_service_type: Optional[str] = None
    trade_no: Optional[str] = None
    vehicle_info: Optional[CarRentalVehicleInfo] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarSaleVehicleInfoDTO import CarSaleVehicleInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportCarsaleBtoborderSyncModel(AlipayModel):
    buy_city_code: Optional[str] = None
    buy_mobile_no: Optional[str] = None
    car_city_code: Optional[str] = None
    charge_amount: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_channel: Optional[str] = None
    plate_no: Optional[str] = None
    second_pid: Optional[str] = None
    sell_mobile_no: Optional[str] = None
    sell_open_id: Optional[str] = None
    sell_user_id: Optional[str] = None
    unpay_amount: Optional[str] = None
    user_id: Optional[str] = None
    vehicle_info: Optional[CarSaleVehicleInfoDTO] = None
    vin: Optional[str] = None

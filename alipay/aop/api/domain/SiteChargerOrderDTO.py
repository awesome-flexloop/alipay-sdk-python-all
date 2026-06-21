#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteChargerOrderDTO(AlipayModel):
    connector_id: Optional[str] = None
    device_order_id: Optional[str] = None
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    pay_channel: Optional[str] = None
    payment_trade_no: Optional[str] = None
    start_charge_seq: Optional[str] = None
    start_time: Optional[str] = None
    station_id: Optional[str] = None
    station_name: Optional[str] = None
    sub_operator_id: Optional[str] = None
    total_elec_money: Optional[str] = None
    total_money: Optional[str] = None
    total_power: Optional[str] = None
    total_real_elec_money: Optional[str] = None
    total_real_service_money: Optional[str] = None
    total_service_money: Optional[str] = None
    user_id: Optional[str] = None

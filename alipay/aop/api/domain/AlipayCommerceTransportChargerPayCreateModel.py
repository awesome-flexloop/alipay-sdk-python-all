#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPayCreateModel(AlipayModel):
    discount_amount: Optional[str] = None
    elec_money: Optional[str] = None
    end_time: Optional[str] = None
    open_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_amount: Optional[str] = None
    real_elec_money: Optional[str] = None
    real_service_money: Optional[str] = None
    reserved_money: Optional[str] = None
    service_money: Optional[str] = None
    soc: Optional[str] = None
    start_time: Optional[str] = None
    stop_reason: Optional[str] = None
    total_amount: Optional[str] = None
    total_power: Optional[str] = None
    user_id: Optional[str] = None

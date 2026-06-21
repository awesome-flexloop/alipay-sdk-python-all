#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrivateChargingOrder(AlipayModel):
    current_a: Optional[str] = None
    current_b: Optional[str] = None
    current_c: Optional[str] = None
    elec_money: Optional[str] = None
    end_time: Optional[str] = None
    equip_id: Optional[str] = None
    open_id: Optional[str] = None
    operator_id: Optional[str] = None
    operator_uid: Optional[str] = None
    sample_time: Optional[str] = None
    soc: Optional[str] = None
    start_charge_seq: Optional[str] = None
    start_charge_seq_stat: Optional[str] = None
    start_time: Optional[str] = None
    total_power: Optional[str] = None
    user_id: Optional[str] = None
    voltage_a: Optional[str] = None
    voltage_b: Optional[str] = None
    voltage_c: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParkingLotChargingRuleInfo(AlipayModel):
    charging_period: Optional[str] = None
    charging_strategy: Optional[str] = None
    charging_unit_fee: Optional[str] = None
    charging_unit_minutes: Optional[str] = None
    enable_rollover_charge_period: Optional[str] = None
    first_charging_span_minutes: Optional[str] = None
    first_charging_unit_fee: Optional[str] = None
    first_charging_unit_minutes: Optional[str] = None
    free_enter_minutes: Optional[str] = None
    free_exit_minutes: Optional[str] = None
    max_fee_per_day: Optional[str] = None

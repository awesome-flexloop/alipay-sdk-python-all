#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookingRule(AlipayModel):
    booking_rule_id: Optional[str] = None
    description: Optional[str] = None
    end_date: Optional[str] = None
    end_hour: Optional[str] = None
    max_adv_hours: Optional[str] = None
    max_amount: Optional[str] = None
    max_days: Optional[str] = None
    min_adv_hours: Optional[str] = None
    min_amount: Optional[str] = None
    min_days: Optional[str] = None
    start_date: Optional[str] = None
    start_hour: Optional[str] = None
    week_set: Optional[str] = None

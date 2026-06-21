#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarSubscriptionOrder(AlipayModel):
    car_deposit: Optional[str] = None
    insurance_premium: Optional[str] = None
    large_deposit_amount: Optional[str] = None
    rental_fee_per_period: Optional[str] = None
    rental_fee_per_period_of_basic: Optional[str] = None
    rental_fee_per_period_of_insurance: Optional[str] = None
    rental_fee_per_period_of_mileage: Optional[str] = None
    rental_fee_per_period_of_quota: Optional[str] = None
    small_deposit_amount: Optional[str] = None
    subscription_duration: Optional[str] = None
    subscription_duration_unit: Optional[str] = None
    subscription_mileage: Optional[str] = None
    traffic_violation_deposit: Optional[str] = None

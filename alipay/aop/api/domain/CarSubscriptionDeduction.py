#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarSubscriptionDeduction(AlipayModel):
    car_deposit_deduct_amount: Optional[str] = None
    rental_fee_commission: Optional[str] = None
    rental_fee_deduct_amount: Optional[str] = None
    rental_fee_deduct_amount_of_basic: Optional[str] = None
    rental_fee_deduct_amount_of_insurance: Optional[str] = None
    rental_fee_deduct_amount_of_mileage: Optional[str] = None
    rental_fee_deduct_amount_of_quota: Optional[str] = None
    rental_fee_deduct_round: Optional[str] = None
    rental_fee_deduct_status: Optional[str] = None
    rental_fee_deduct_time: Optional[str] = None
    traffic_violation_deposit_deduct_amount: Optional[str] = None

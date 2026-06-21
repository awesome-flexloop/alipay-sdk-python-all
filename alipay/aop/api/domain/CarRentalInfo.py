#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarRentalInfo(AlipayModel):
    billing_start_time: Optional[str] = None
    driving_duration: Optional[str] = None
    driving_mileage: Optional[str] = None
    duration_unit_price: Optional[str] = None
    estimate_lease_end_time: Optional[str] = None
    estimate_lease_start_time: Optional[str] = None
    free_cancellation_time: Optional[str] = None
    mileage_unit_price: Optional[str] = None
    package_duration: Optional[str] = None
    package_mileage: Optional[str] = None
    package_name: Optional[str] = None
    real_lease_end_time: Optional[str] = None
    real_lease_start_time: Optional[str] = None
    shopid_car_return: Optional[str] = None
    shopid_car_taken: Optional[str] = None
    upper_limit_amount: Optional[str] = None

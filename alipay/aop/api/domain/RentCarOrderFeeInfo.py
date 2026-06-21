#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DailyCarRentalFee import DailyCarRentalFee
from alipay.aop.api.domain.RentCarFeeItem import RentCarFeeItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarOrderFeeInfo(AlipayModel):
    basic_guarantee_fee: Optional[RentCarFeeItem] = None
    daily_car_rental_fee_detail: Optional[List[DailyCarRentalFee]] = None
    home_return_fee: Optional[RentCarFeeItem] = None
    home_send_fee: Optional[RentCarFeeItem] = None
    more_guarantee_service_fee: Optional[RentCarFeeItem] = None
    nigh_return_fee: Optional[RentCarFeeItem] = None
    night_send_fee: Optional[RentCarFeeItem] = None
    offsite_drop_off_fee: Optional[RentCarFeeItem] = None
    other_fee_list: Optional[List[RentCarFeeItem]] = None
    rent_fee: Optional[RentCarFeeItem] = None
    store_service_fee: Optional[RentCarFeeItem] = None
    value_added_service_fee: Optional[List[RentCarFeeItem]] = None

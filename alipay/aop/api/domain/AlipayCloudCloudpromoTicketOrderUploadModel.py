#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TicketUserInfo import TicketUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoTicketOrderUploadModel(AlipayModel):
    actual_amount: Optional[str] = None
    contacter: Optional[TicketUserInfo] = None
    discount_amount: Optional[str] = None
    end_time: Optional[str] = None
    entry_end_time: Optional[str] = None
    entry_start_time: Optional[str] = None
    good_desc: Optional[str] = None
    good_id: Optional[str] = None
    good_name: Optional[str] = None
    invalid_dates: Optional[str] = None
    invalid_day_in_week: Optional[str] = None
    location_name: Optional[str] = None
    num: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_modified_time: Optional[str] = None
    passagers: Optional[List[TicketUserInfo]] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    unit_price: Optional[str] = None

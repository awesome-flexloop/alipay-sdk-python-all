#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceBookingQueryModel(AlipayModel):
    booking_end_date: Optional[str] = None
    booking_ids: Optional[str] = None
    booking_start_date: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    phone: Optional[str] = None
    shop_id: Optional[str] = None
    status_list: Optional[str] = None

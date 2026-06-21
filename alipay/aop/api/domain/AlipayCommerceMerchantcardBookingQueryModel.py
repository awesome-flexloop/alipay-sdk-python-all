#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardBookingQueryModel(AlipayModel):
    booking_end_date: Optional[str] = None
    booking_ids: Optional[str] = None
    booking_start_date: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    phone: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None

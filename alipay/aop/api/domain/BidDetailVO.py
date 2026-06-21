#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BidDetailVO(AlipayModel):
    bid_close_date: Optional[str] = None
    bid_lasts_day: Optional[str] = None
    bid_name: Optional[str] = None
    bid_no: Optional[str] = None
    bid_open_date: Optional[str] = None
    bid_open_date_str: Optional[str] = None
    bid_type: Optional[str] = None
    location_code: Optional[str] = None
    location_name: Optional[str] = None
    location_place: Optional[str] = None

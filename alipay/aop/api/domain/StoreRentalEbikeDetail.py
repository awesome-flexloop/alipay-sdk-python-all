#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreRentalEbikeDetail(AlipayModel):
    ebike_id: Optional[str] = None
    ebike_image_url: Optional[str] = None
    ebike_name: Optional[str] = None
    ebike_service_desc: Optional[str] = None
    order_link_url: Optional[str] = None
    rental_period_type: Optional[str] = None
    rental_price: Optional[str] = None

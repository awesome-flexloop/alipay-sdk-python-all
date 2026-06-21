#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LeadsProductTypeDTO(AlipayModel):
    activation_start_date_time: Optional[str] = None
    amortization_end_date_time: Optional[str] = None
    ep_name: Optional[str] = None
    id: Optional[str] = None
    offline_commodity_description: Optional[str] = None
    product_model: Optional[str] = None

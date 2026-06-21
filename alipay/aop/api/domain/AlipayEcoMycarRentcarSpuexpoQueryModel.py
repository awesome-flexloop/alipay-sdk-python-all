#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarSpuexpoQueryModel(AlipayModel):
    bizdate: Optional[str] = None
    car_type: Optional[str] = None
    city_name: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    veh_name: Optional[str] = None

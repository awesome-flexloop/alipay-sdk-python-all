#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarQuotefilterQueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    sku_id: Optional[str] = None
    sku_sname: Optional[str] = None
    start_city_name: Optional[str] = None

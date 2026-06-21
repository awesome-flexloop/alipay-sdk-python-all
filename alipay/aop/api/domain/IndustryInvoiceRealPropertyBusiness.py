#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryInvoiceRealPropertyBusiness(AlipayModel):
    cross_city_flag: Optional[str] = None
    end_time: Optional[str] = None
    plate_no_list: Optional[str] = None
    real_property_address: Optional[str] = None
    real_property_area: Optional[str] = None
    real_property_cert_no: Optional[str] = None
    real_property_city: Optional[str] = None
    real_property_code: Optional[str] = None
    real_property_province: Optional[str] = None
    serial_no: Optional[str] = None
    start_time: Optional[str] = None

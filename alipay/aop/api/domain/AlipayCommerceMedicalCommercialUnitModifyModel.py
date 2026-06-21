#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialUnitModifyModel(AlipayModel):
    action: Optional[str] = None
    out_product_id_list: Optional[str] = None
    unit_address: Optional[str] = None
    unit_city_code: Optional[str] = None
    unit_contact_number: Optional[str] = None
    unit_latitude: Optional[str] = None
    unit_longitude: Optional[str] = None
    unit_name: Optional[str] = None
    unit_opening_hours: Optional[str] = None
    unit_out_code: Optional[str] = None
    unit_out_pid: Optional[str] = None
    unit_status: Optional[str] = None

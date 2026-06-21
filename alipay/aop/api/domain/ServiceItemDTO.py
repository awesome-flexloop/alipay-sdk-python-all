#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceItemDTO(AlipayModel):
    accept_conditions: Optional[str] = None
    city_code: Optional[str] = None
    consult_tel: Optional[str] = None
    implementation_subject: Optional[str] = None
    material_list: Optional[str] = None
    name: Optional[str] = None
    out_item_id: Optional[str] = None
    process: Optional[str] = None
    process_location: Optional[str] = None
    process_time: Optional[str] = None
    run_status: Optional[str] = None
    service_object: Optional[str] = None
    subject_juridical: Optional[str] = None
    subject_nature: Optional[str] = None
    url: Optional[str] = None

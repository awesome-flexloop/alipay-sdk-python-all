#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcrIdentifyResult(AlipayModel):
    addr: Optional[str] = None
    address: Optional[str] = None
    birth: Optional[str] = None
    business: Optional[str] = None
    captial: Optional[str] = None
    card_num: Optional[str] = None
    code: Optional[str] = None
    end_date: Optional[str] = None
    engine_num: Optional[str] = None
    establish_date: Optional[str] = None
    issue_date: Optional[str] = None
    msg: Optional[str] = None
    name: Optional[str] = None
    nationality: Optional[str] = None
    num: Optional[str] = None
    owner: Optional[str] = None
    person: Optional[str] = None
    plate_num: Optional[str] = None
    reg_num: Optional[str] = None
    register_date: Optional[str] = None
    request_id: Optional[str] = None
    sex: Optional[str] = None
    start_date: Optional[str] = None
    success: Optional[str] = None
    trace_id: Optional[str] = None
    use_character: Optional[str] = None
    valid_period: Optional[str] = None
    vehicle_type: Optional[str] = None
    vin: Optional[str] = None

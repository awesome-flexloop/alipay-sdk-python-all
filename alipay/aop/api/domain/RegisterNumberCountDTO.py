#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegisterNumberCountDTO(AlipayModel):
    add_number_flag: Optional[str] = None
    available_num: Optional[str] = None
    detail_url: Optional[str] = None
    fee: Optional[str] = None
    number_open_time: Optional[str] = None
    number_status: Optional[str] = None
    period: Optional[str] = None
    pre_unit: Optional[str] = None
    register_id: Optional[str] = None

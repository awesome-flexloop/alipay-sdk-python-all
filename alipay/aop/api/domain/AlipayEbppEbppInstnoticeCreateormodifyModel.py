#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppInstnoticeCreateormodifyModel(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    expired_time: Optional[str] = None
    notice_content: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    start_time: Optional[str] = None

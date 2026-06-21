#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehLimitDetailsResDTO(AlipayModel):
    isv_code: Optional[str] = None
    lbs_city_code: Optional[str] = None
    limit_area: Optional[str] = None
    limit_rule_detail: Optional[str] = None
    limit_rule_name: Optional[str] = None
    limit_tail_num: Optional[str] = None
    limit_time: Optional[str] = None

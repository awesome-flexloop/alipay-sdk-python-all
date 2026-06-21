#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CampusInfo import CampusInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SchoolBaseInfo(AlipayModel):
    campus_info: Optional[List[CampusInfo]] = None
    city_code: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    inst_std_code: Optional[str] = None
    province_code: Optional[str] = None

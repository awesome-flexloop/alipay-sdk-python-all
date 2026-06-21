#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FilterItem(AlipayModel):
    department_id: Optional[str] = None
    schedule_date: Optional[str] = None
    sub_hospital_uniq_code: Optional[str] = None

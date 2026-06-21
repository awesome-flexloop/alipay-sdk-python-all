#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessPoint(AlipayModel):
    point_desc: Optional[str] = None
    point_id: Optional[str] = None
    point_name: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None

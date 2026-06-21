#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataBusinessPointCreateModel(AlipayModel):
    business_id: Optional[str] = None
    point_desc: Optional[str] = None
    point_name: Optional[str] = None
    remark: Optional[str] = None

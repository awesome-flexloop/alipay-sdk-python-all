#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataDataDetailQueryModel(AlipayModel):
    business_id: Optional[str] = None
    end_time: Optional[str] = None
    point_id: Optional[str] = None
    start_time: Optional[str] = None
    sub_biz_id: Optional[str] = None

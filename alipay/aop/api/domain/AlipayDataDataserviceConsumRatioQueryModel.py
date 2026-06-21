#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceConsumRatioQueryModel(AlipayModel):
    area_code: Optional[str] = None
    area_type: Optional[str] = None
    data_type: Optional[str] = None
    end_date: Optional[str] = None
    start_date: Optional[str] = None

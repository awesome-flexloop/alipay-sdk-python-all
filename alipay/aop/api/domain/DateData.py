#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndicatorData import IndicatorData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DateData(AlipayModel):
    date: Optional[str] = None
    indicator_data_list: Optional[List[IndicatorData]] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConversionDataDetail import ConversionDataDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataDetail(AlipayModel):
    biz_date: Optional[str] = None
    click: Optional[str] = None
    conversion_data_list: Optional[List[ConversionDataDetail]] = None
    cost: Optional[str] = None
    impression: Optional[str] = None
    outer_id: Optional[str] = None

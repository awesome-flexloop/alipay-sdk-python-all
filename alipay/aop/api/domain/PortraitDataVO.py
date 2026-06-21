#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PortraitValue import PortraitValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PortraitDataVO(AlipayModel):
    coverage: Optional[str] = None
    data_list: Optional[List[PortraitValue]] = None
    portrait_desc: Optional[str] = None
    portrait_key: Optional[str] = None
    portrait_name: Optional[str] = None
    report_date: Optional[str] = None

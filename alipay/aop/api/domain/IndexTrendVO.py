#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndexTrendVO(AlipayModel):
    end_date: Optional[str] = None
    index_desc: Optional[str] = None
    index_key: Optional[str] = None
    index_name: Optional[str] = None
    index_value: Optional[str] = None
    report_date: Optional[str] = None
    start_date: Optional[str] = None

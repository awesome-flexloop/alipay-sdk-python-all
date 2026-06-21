#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountExrateSourcerateQueryModel(AlipayModel):
    end_time: Optional[str] = None
    generate_date: Optional[str] = None
    is_exception: Optional[str] = None
    rate_source_code: Optional[str] = None
    size: Optional[str] = None
    start_time: Optional[str] = None

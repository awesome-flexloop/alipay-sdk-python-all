#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArrangementOpenQueryResultVO(AlipayModel):
    ar_no: Optional[str] = None
    ar_status: Optional[str] = None
    ext_data: Optional[str] = None
    invalid_date: Optional[str] = None
    sign_date: Optional[str] = None
    valid_date: Optional[str] = None

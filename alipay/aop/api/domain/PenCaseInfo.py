#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PenCaseInfo(AlipayModel):
    credit_code: Optional[str] = None
    illegact_type: Optional[str] = None
    open_date: Optional[str] = None
    pen_auth: Optional[str] = None
    pen_con: Optional[str] = None
    pen_dec_no: Optional[str] = None
    pendeciss_date: Optional[str] = None
    unit_name: Optional[str] = None

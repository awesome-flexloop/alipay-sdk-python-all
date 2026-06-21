#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CodeNOList(AlipayModel):
    amount: Optional[str] = None
    code_no: Optional[str] = None
    sub_type: Optional[str] = None
    ticket_type: Optional[str] = None
    valid_date: Optional[str] = None

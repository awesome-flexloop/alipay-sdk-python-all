#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayTermVO(AlipayModel):
    end_date: Optional[str] = None
    start_date: Optional[str] = None
    term: Optional[str] = None
    term_unit: Optional[str] = None

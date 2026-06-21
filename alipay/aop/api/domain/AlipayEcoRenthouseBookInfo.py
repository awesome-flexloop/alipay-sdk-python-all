#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseBookInfo(AlipayModel):
    book_amount: Optional[str] = None
    book_sale_amount: Optional[str] = None
    latest_signing_date: Optional[str] = None
    lease_begin_date: Optional[str] = None
    lease_end_date: Optional[str] = None
    remark: Optional[str] = None

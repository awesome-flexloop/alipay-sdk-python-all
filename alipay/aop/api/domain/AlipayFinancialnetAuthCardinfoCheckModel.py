#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthCardinfoCheckModel(AlipayModel):
    card_bin_check: Optional[str] = None
    card_no: Optional[str] = None
    cvv_2: Optional[str] = None
    do_update: Optional[str] = None
    valid_date: Optional[str] = None

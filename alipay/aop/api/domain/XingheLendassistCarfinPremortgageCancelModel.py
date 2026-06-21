#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinPremortgageCancelModel(AlipayModel):
    apply_no: Optional[str] = None
    lend_apply_no: Optional[str] = None
    mortgage_no: Optional[str] = None
    out_apply_no: Optional[str] = None
    out_lend_apply_no: Optional[str] = None

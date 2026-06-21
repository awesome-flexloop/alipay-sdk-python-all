#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanApplyCreateModel(AlipayModel):
    apply_amt: Optional[str] = None
    cert_no: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    ratio: Optional[str] = None
    scene: Optional[str] = None

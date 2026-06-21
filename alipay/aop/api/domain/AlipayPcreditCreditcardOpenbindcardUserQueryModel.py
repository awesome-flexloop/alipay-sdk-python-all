#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditCreditcardOpenbindcardUserQueryModel(AlipayModel):
    biz_code: Optional[str] = None
    cert_no: Optional[str] = None
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None

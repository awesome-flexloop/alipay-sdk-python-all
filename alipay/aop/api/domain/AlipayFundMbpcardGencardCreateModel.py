#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardGencardCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_mode: Optional[str] = None

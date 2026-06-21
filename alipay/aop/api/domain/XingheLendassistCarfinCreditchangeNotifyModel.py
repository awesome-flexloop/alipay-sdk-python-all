#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Credit import Credit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinCreditchangeNotifyModel(AlipayModel):
    apply_no: Optional[str] = None
    credit_list: Optional[List[Credit]] = None
    out_apply_no: Optional[str] = None

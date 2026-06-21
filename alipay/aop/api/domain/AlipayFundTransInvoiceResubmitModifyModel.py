#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransInvoiceResubmitModifyModel(AlipayModel):
    biz_no: Optional[str] = None
    is_block: Optional[str] = None
    uid_range: Optional[str] = None

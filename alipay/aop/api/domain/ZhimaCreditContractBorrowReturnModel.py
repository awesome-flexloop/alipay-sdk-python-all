#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditContractBorrowReturnModel(AlipayModel):
    category: Optional[str] = None
    ext: Optional[str] = None
    out_trans_no: Optional[str] = None
    service_id: Optional[str] = None
    subjects_returned: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditContractBorrowCreateModel(AlipayModel):
    category: Optional[str] = None
    ext: Optional[str] = None
    gmt_borrow: Optional[str] = None
    gmt_due: Optional[str] = None
    out_trans_no: Optional[str] = None
    service_id: Optional[str] = None
    subjects_borrowed: Optional[str] = None

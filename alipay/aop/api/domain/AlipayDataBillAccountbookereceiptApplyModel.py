#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillAccountbookereceiptApplyModel(AlipayModel):
    agreement_no: Optional[str] = None
    key: Optional[str] = None
    store_no: Optional[str] = None
    type: Optional[str] = None

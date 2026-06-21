#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceApplyResultSyncModel(AlipayModel):
    apply_id: Optional[str] = None
    result: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    tax_apply_id: Optional[str] = None

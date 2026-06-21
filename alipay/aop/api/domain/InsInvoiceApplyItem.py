#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsInvoiceApplyItem(AlipayModel):
    apply_scope: Optional[str] = None
    expense_type: Optional[str] = None
    ins_biz_no: Optional[str] = None
    ins_biz_type: Optional[str] = None

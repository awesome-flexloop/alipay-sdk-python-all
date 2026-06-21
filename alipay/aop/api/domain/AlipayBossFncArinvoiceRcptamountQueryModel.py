#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncArinvoiceRcptamountQueryModel(AlipayModel):
    ar_no: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_date_begin: Optional[str] = None
    invoice_date_end: Optional[str] = None
    invoice_mode: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    product_code: Optional[str] = None
    type: Optional[str] = None

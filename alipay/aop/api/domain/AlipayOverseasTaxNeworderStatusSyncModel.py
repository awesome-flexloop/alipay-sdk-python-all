#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxNeworderStatusSyncModel(AlipayModel):
    doc_id: Optional[str] = None
    extend_param: Optional[str] = None
    status: Optional[str] = None
    status_change_time: Optional[str] = None
    status_msg: Optional[str] = None
    tax_order_no: Optional[str] = None
    tax_payment_no: Optional[str] = None

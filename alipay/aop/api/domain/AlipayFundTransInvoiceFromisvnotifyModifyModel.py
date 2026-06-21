#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransInvoiceFromisvnotifyModifyModel(AlipayModel):
    area: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_number: Optional[str] = None
    is_old_data_sync: Optional[str] = None
    payer_id_type: Optional[str] = None
    payer_id_value: Optional[str] = None
    user_id: Optional[str] = None

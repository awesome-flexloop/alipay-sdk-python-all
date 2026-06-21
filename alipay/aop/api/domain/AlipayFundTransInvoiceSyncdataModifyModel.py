#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransInvoiceSyncdataModifyModel(AlipayModel):
    amount: Optional[str] = None
    area: Optional[str] = None
    file_type: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_name: Optional[str] = None
    invoice_number: Optional[str] = None
    invoice_type: Optional[str] = None
    is_block: Optional[str] = None
    is_old_data_sync: Optional[str] = None
    open_biz_no: Optional[str] = None
    party_code: Optional[str] = None
    party_name: Optional[str] = None
    payer_id: Optional[str] = None
    payer_id_type: Optional[str] = None
    payer_id_value: Optional[str] = None
    payer_name: Optional[str] = None
    status: Optional[str] = None
    time: Optional[str] = None
    trade_no_list: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None
    user_id: Optional[str] = None
    verify: Optional[str] = None

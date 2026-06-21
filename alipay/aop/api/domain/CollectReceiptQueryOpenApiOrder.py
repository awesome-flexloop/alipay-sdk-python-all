#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectReceiptQueryOpenApiOrder(AlipayModel):
    ccy: Optional[str] = None
    channel_list: Optional[str] = None
    channel_log_no: Optional[str] = None
    collect_end_date: Optional[str] = None
    collect_start_date: Optional[str] = None
    inst_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    payee_account_no: Optional[str] = None
    payer_account_no: Optional[str] = None
    payer_ip_role_id: Optional[str] = None
    receipt_no: Optional[str] = None
    source_list: Optional[str] = None
    status_list: Optional[str] = None

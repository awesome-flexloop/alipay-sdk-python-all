#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEnterpriseconsumeEnterpriseopenruleCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    bill_month_day: Optional[str] = None
    enterprise_id: Optional[str] = None
    invoice_rule_name: Optional[str] = None
    invoice_title_id: Optional[str] = None
    open_mode: Optional[str] = None
    receive_address: Optional[str] = None
    receive_name: Optional[str] = None
    receive_phone: Optional[str] = None
    seller_type: Optional[str] = None
    tag: Optional[str] = None

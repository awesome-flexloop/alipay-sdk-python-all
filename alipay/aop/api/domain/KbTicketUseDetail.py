#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbTicketUseDetail(AlipayModel):
    buyer_pay_amount: Optional[str] = None
    discount_amount: Optional[str] = None
    invoice_amount: Optional[str] = None
    koubei_subsidy_amount: Optional[str] = None
    receipt_amount: Optional[str] = None
    ticket_code: Optional[str] = None
    ticket_trans_id: Optional[str] = None

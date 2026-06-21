#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarPromoTicketPushModel(AlipayModel):
    apply_no: Optional[str] = None
    apply_status: Optional[str] = None
    code_no: Optional[str] = None
    ticket_id: Optional[str] = None

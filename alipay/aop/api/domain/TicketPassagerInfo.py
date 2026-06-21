#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketPassagerInfo(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    mobile_no: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    uid: Optional[str] = None

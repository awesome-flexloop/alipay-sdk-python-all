#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorldTicketType(AlipayModel):
    ticket_type_code: Optional[str] = None
    ticket_type_desc: Optional[str] = None
    ticket_type_name: Optional[str] = None

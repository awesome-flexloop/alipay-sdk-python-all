#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupTicketSKU import GroupTicketSKU
from alipay.aop.api.domain.TicketSKU import TicketSKU
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketProduct(AlipayModel):
    group: Optional[str] = None
    group_ticket_products: Optional[List[GroupTicketSKU]] = None
    ticket_products: Optional[List[TicketSKU]] = None
    ticket_type: Optional[str] = None

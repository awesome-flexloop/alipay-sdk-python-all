#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketCodeQueryResponse(AlipayModel):
    available_quantity: Optional[str] = None
    effect_date: Optional[str] = None
    expire_date: Optional[str] = None
    item_goods_ids: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    ticket_display_mode: Optional[str] = None
    ticket_id: Optional[str] = None
    ticket_status: Optional[str] = None
    time_cards: Optional[str] = None
    total_quantity: Optional[str] = None

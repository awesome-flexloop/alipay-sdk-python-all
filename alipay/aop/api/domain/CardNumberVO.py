#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardNumberVO(AlipayModel):
    card_template_id: Optional[str] = None
    count: Optional[str] = None
    name: Optional[str] = None
    pi_url: Optional[str] = None
    pi_url_dis: Optional[str] = None
    selected_count: Optional[str] = None
    serial: Optional[str] = None

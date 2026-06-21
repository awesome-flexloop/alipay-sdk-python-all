#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnswerItemDetail(AlipayModel):
    accept_conditions: Optional[str] = None
    check_list: Optional[str] = None
    id: Optional[str] = None
    link: Optional[str] = None
    location: Optional[str] = None
    name: Optional[str] = None
    service_item_id: Optional[str] = None

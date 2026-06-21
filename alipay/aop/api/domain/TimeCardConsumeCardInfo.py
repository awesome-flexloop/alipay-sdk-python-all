#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeCardConsumeCardInfo(AlipayModel):
    card_id: Optional[str] = None
    desc: Optional[str] = None
    item_id: Optional[str] = None
    logo: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiveConfigVO(AlipayModel):
    give_icon: Optional[str] = None
    give_title: Optional[str] = None
    give_url: Optional[str] = None
    give_url_title: Optional[str] = None

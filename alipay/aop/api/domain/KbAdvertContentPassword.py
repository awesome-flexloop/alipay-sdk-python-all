#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertContentPassword(AlipayModel):
    password: Optional[str] = None
    share_page_url: Optional[str] = None

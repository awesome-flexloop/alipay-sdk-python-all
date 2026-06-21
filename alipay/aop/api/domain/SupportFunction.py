#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupportFunction(AlipayModel):
    card_name: Optional[str] = None
    card_type: Optional[str] = None
    function_type: Optional[str] = None
    goto_url: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Keyword import Keyword
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Context(AlipayModel):
    action_name: Optional[str] = None
    first: Optional[Keyword] = None
    head_color: Optional[str] = None
    keyword1: Optional[Keyword] = None
    keyword2: Optional[Keyword] = None
    remark: Optional[Keyword] = None
    url: Optional[str] = None

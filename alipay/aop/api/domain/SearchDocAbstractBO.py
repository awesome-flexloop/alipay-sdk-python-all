#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchDocAbstractBO(AlipayModel):
    abstract_offline: Optional[str] = None
    abstract_online: Optional[str] = None
    snippet: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmockNewinterfaceQueryModel(AlipayModel):
    string_2: Optional[str] = None
    string_un: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenWanxintestaaaQueryModel(AlipayModel):
    age: Optional[str] = None
    agee: Optional[str] = None
    demo: Optional[str] = None
    test: Optional[str] = None
    ty: Optional[str] = None

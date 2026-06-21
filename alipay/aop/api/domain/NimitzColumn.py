#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NimitzCell import NimitzCell
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NimitzColumn(AlipayModel):
    cells: Optional[List[NimitzCell]] = None
    kind: Optional[str] = None
    name: Optional[str] = None

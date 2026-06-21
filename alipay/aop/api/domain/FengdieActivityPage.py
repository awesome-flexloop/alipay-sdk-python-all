#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FengdieActivitySchemaData import FengdieActivitySchemaData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieActivityPage(AlipayModel):
    id: Optional[str] = None
    name: Optional[str] = None
    schema: Optional[List[FengdieActivitySchemaData]] = None
    snapshot: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None

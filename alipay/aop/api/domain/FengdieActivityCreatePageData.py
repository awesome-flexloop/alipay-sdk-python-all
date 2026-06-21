#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FengdieActivityCreatePageData(AlipayModel):
    name: Optional[str] = None
    schema_data: Optional[str] = None
